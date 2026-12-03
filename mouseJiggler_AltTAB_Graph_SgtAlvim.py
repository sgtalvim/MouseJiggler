import pyautogui
import random
import math
import os
import queue
import sys
import threading
import tkinter as tk

try:
    import pystray
    from PIL import Image, ImageDraw
    _TRAY_AVAILABLE = True
except Exception:
    _TRAY_AVAILABLE = False

pyautogui.FAILSAFE = False

# Evento usado para interromper a execução das funções escolhidas.
stop_event = threading.Event()
_worker_thread = None

# Flags do Windows para manter a sessão ativa.
_ES_CONTINUOUS = 0x80000000
_ES_SYSTEM_REQUIRED = 0x00000001
_ES_DISPLAY_REQUIRED = 0x00000002


def _manter_sessao_ativa(ativo: bool) -> None:
    """
    Impede que o Windows desligue o monitor, ative o protetor de tela
    ou bloqueie a sessão enquanto o programa estiver executando.

    Mover o cursor com o PyAutoGUI não conta como atividade do usuário
    para o Windows, por isso é necessário avisar o sistema explicitamente.
    O estado vale para a thread que fez a chamada.
    """
    if sys.platform != 'win32':
        return
    try:
        import ctypes
        if ativo:
            flags = _ES_CONTINUOUS | _ES_SYSTEM_REQUIRED | _ES_DISPLAY_REQUIRED
        else:
            flags = _ES_CONTINUOUS
        ctypes.windll.kernel32.SetThreadExecutionState(flags)
    except Exception:
        # Em sistemas sem a API disponível, apenas segue sem o bloqueio.
        pass

# Fila de ações que precisam rodar na thread principal do Tkinter.
_ui_queue: "queue.Queue" = queue.Queue()


def _agendar(acao) -> None:
    """
    Agenda uma ação para ser executada na thread principal do Tkinter.
    Chamar widgets do Tkinter de outras threads não é seguro.
    """
    _ui_queue.put(acao)


def alternar_telas() -> None:
    """
    Alterna a tela ativa usando Alt + Tab
    um número aleatório de vezes.
    """
    if stop_event.is_set():
        return
    max_alternar = random.randint(1, 5)
    pyautogui.keyDown('alt')
    try:
        for _ in range(max_alternar):
            if stop_event.is_set():
                break
            pyautogui.press('tab')
    finally:
        # Garante que o Alt seja liberado mesmo em caso de erro ou parada.
        pyautogui.keyUp('alt')


def mover_mouse(duration: float = 5.0) -> None:
    """
    Move o mouse para uma coordenada aleatória.
    """
    if stop_event.is_set():
        return
    coords = get_random_coords()
    pyautogui.moveTo(
        x=coords[0],
        y=coords[1],
        duration=duration
    )


def mov_mini_45s() -> None:
    """
    Faz um pequeno movimento diagonal do mouse,
    usado a cada 45 segundos para evitar o bloqueio da tela.
    """
    if stop_event.is_set():
        return
    direcao = random.choice([(1, 1), (1, -1), (-1, 1), (-1, -1)])
    deslocamento = random.randint(5, 15)
    pyautogui.moveRel(
        direcao[0] * deslocamento,
        direcao[1] * deslocamento,
        duration=0.2
    )


def _coordenada(limite: int) -> int:
    """
    Escolhe uma coordenada válida, tolerando telas muito pequenas
    ou sem display (onde o tamanho pode vir zerado).
    """
    if limite < 300:
        return max(0, limite // 2)
    return random.randint(100, limite - 200)


def get_random_coords() -> list:
    """
    Retorna uma lista de coordenadas
    no formato [x=1980, y=1080]
    """
    screen = pyautogui.size()
    return [_coordenada(int(screen[0])), _coordenada(int(screen[1]))]


def _executar(escolhas, duration: float = 5.0, interval: float = 10.0) -> None:
    """
    Executa em loop as funções escolhidas, todas no mesmo ciclo,
    até que stop_event seja sinalizado.
    """
    _manter_sessao_ativa(True)
    try:
        while not stop_event.is_set():
            if 'alternar' in escolhas:
                alternar_telas()
            if 'mini' in escolhas:
                mov_mini_45s()
                # "Alternar telas", quando marcada junto, segue este mesmo período.
                periodo = 45.0
            elif 'mover' in escolhas:
                mover_mouse(duration=duration)
                # "Alternar telas", quando marcada junto, segue este mesmo período.
                periodo = interval
            else:
                # "Alternar telas" sozinha repete a cada 30 segundos.
                periodo = 30.0
            if stop_event.wait(periodo):
                break
    finally:
        _manter_sessao_ativa(False)


def _executar_seguro(escolhas, duration: float, interval: float, status_var) -> None:
    """
    Executa o loop de trabalho e devolve o controle da interface
    mesmo quando ocorre um erro na thread de execução.
    """
    global _worker_thread
    erro = None
    try:
        _executar(escolhas, duration=duration, interval=interval)
    except Exception as exc:
        erro = exc
    finally:
        stop_event.set()
        _worker_thread = None

        def _finalizar():
            if erro is not None:
                status_var.set(f"Parado (erro: {erro})")
            else:
                status_var.set("Parado")

        _agendar(_finalizar)


def _iniciar_janela(root, var_mover, var_alt, var_mini, status_var, entry_duration, entry_interval) -> None:
    global _worker_thread
    if _worker_thread is not None and _worker_thread.is_alive():
        status_var.set("Já está em execução.")
        return
    escolhas = []
    if var_mover.get():
        escolhas.append('mover')
    if var_alt.get():
        escolhas.append('alternar')
    if var_mini.get():
        escolhas.append('mini')
    if var_mover.get() and var_mini.get():
        status_var.set("Escolha apenas uma: Mov mini 45s ou Mover mouse.")
        return
    if not escolhas:
        status_var.set("Selecione ao menos uma função.")
        return
    try:
        duration = float(entry_duration.get())
        interval = float(entry_interval.get())
    except ValueError:
        status_var.set("Valores inválidos.")
        return
    if not math.isfinite(duration) or not math.isfinite(interval):
        status_var.set("Valores inválidos.")
        return
    if duration <= 0 or interval <= 0:
        status_var.set("Valores devem ser > 0.")
        return
    stop_event.clear()
    _worker_thread = threading.Thread(
        target=_executar_seguro,
        args=(escolhas, duration, interval, status_var),
        daemon=True
    )
    _worker_thread.start()
    status_var.set("Executando...")


def _parar(status_var) -> None:
    if _worker_thread is None or not _worker_thread.is_alive():
        status_var.set("Parado")
        return
    stop_event.set()
    status_var.set("Parando...")


def abrir_janela() -> None:
    """
    Abre a janela de configuração/controle
    para escolher e executar as funções.
    """
    root = tk.Tk()
    root.title("Mouse Jiggler - SgtAlvim")
    root.geometry("320x245")

    # Define o ícone da janela quando o arquivo de ícone estiver disponível.
    try:
        _base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
        _icon_path = os.path.join(_base, "icone.png")
        if os.path.exists(_icon_path):
            # Mantém a referência viva enquanto a janela existir.
            root._icon_img = tk.PhotoImage(file=_icon_path)
            root.iconphoto(True, root._icon_img)
    except Exception as exc:
        if sys.stderr is not None:
            print(f"Aviso: não foi possível carregar o ícone: {exc}", file=sys.stderr)

    tk.Label(root, text="Escolha as funções a executar:").pack(pady=8)

    var_mover = tk.IntVar(value=0)
    var_alt = tk.IntVar(value=1)
    var_mini = tk.IntVar(value=0)

    # "Mov mini 45s" e "Mover mouse" são mutuamente exclusivos:
    # marcar um desmarca o outro. "Alternar telas" é independente.
    def _exclusivo(origem, outra):
        if origem.get():
            outra.set(0)

    tk.Checkbutton(root, text="Alternar telas", variable=var_alt).pack(anchor='w', padx=20)
    tk.Checkbutton(root, text="Mov mini 45s", variable=var_mini,
                   command=lambda: _exclusivo(var_mini, var_mover)).pack(anchor='w', padx=20)
    tk.Checkbutton(root, text="Mover mouse", variable=var_mover,
                   command=lambda: _exclusivo(var_mover, var_mini)).pack(anchor='w', padx=20)

    # Configuração de velocidade (duração do movimento) e intervalo entre movimentos.
    cfg = tk.Frame(root)
    cfg.pack(pady=4, padx=20, fill='x')
    tk.Label(cfg, text="Duração movimento (s):", anchor='w').grid(row=0, column=0, sticky='w')
    entry_duration = tk.Entry(cfg, width=8)
    entry_duration.insert(0, "5")
    entry_duration.grid(row=0, column=1, padx=4)
    tk.Label(cfg, text="Intervalo entre movimentos (s):", anchor='w').grid(row=1, column=0, sticky='w')
    entry_interval = tk.Entry(cfg, width=8)
    entry_interval.insert(0, "10")
    entry_interval.grid(row=1, column=1, padx=4)

    status_var = tk.StringVar(value="Parado")
    tk.Label(root, textvariable=status_var).pack(pady=8)

    botoes = tk.Frame(root)
    botoes.pack(pady=8)
    tk.Button(botoes, text="Iniciar", width=12,
              command=lambda: _iniciar_janela(root, var_mover, var_alt, var_mini, status_var, entry_duration, entry_interval)).pack(side='left', padx=5)
    tk.Button(botoes, text="Parar", width=12,
              command=lambda: _parar(status_var)).pack(side='left', padx=5)

    tray_icon = {'obj': None}
    ativo = {'flag': True}

    def _processar_fila():
        """Executa na thread principal as ações pedidas por outras threads."""
        if not ativo['flag']:
            return
        try:
            while True:
                acao = _ui_queue.get_nowait()
                try:
                    acao()
                except Exception:
                    pass
        except queue.Empty:
            pass
        root.after(100, _processar_fila)

    root.after(100, _processar_fila)

    def mostrar_janela():
        root.deiconify()
        root.lift()
        root.focus_force()

    def _imagem_bandeja():
        _base = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
        _caminho = os.path.join(_base, "icone.png")
        if os.path.exists(_caminho):
            try:
                return Image.open(_caminho).convert('RGBA').resize((64, 64))
            except Exception:
                pass
        img = Image.new('RGB', (64, 64), (30, 144, 255))
        ImageDraw.Draw(img).ellipse((16, 16, 48, 48), fill='white')
        return img

    def _criar_bandeja():
        menu = pystray.Menu(
            pystray.MenuItem('Mostrar', lambda icon, item: _agendar(mostrar_janela), default=True),
            pystray.MenuItem('Sair', lambda icon, item: _agendar(fechar_aplicacao)),
        )
        icon = pystray.Icon('mousejiggler', _imagem_bandeja(), 'Mouse Jiggler', menu)
        tray_icon['obj'] = icon
        threading.Thread(target=icon.run, daemon=True).start()

    def fechar_aplicacao():
        # Sempre executada na thread principal do Tkinter.
        ativo['flag'] = False
        stop_event.set()
        if tray_icon['obj'] is not None:
            try:
                tray_icon['obj'].stop()
            except Exception:
                pass
        root.destroy()

    def minimizar_para_bandeja():
        if not _TRAY_AVAILABLE:
            status_var.set("Bandeja indisponível (pystray/Pillow não instalados).")
            return
        if tray_icon['obj'] is None:
            _criar_bandeja()
        root.withdraw()

    root.protocol("WM_DELETE_WINDOW", fechar_aplicacao)

    tk.Button(root, text="Minimizar para bandeja", width=20,
              command=minimizar_para_bandeja).pack(pady=4)

    root.mainloop()


if __name__ == "__main__":
    """
    Abre a janela de controle do programa.
    """
    print('Feche a janela ou use "Parar" para encerrar.')
    try:
        abrir_janela()
    except KeyboardInterrupt:
        print("\n")

# métodos do PyAutoGUI utilizados:
# .size() Retorna a largura e a altura da resolução atual da tela.
# .moveTo(x, y, duration)Move o cursor do mouse para as coordenadas XY ao longo de um determinado período de tempo, em segundos.
# .keyDown(key)pressiona a tecla e mantém o botão pressionado.
# .keyUp(key)libera uma tecla que estava pressionada porkeyDown()
# .keyPress(key)pressiona a tecla indicada e combina, keyDown()seguido porkeyUp()