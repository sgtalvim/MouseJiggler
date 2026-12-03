# Mouse Jiggler - SgtAlvim

<p align="center"><img src="icone.png" alt="Mouse Jiggler"></p>

[English version](README.en.md)

Conjunto de scripts em Python que evitam que o computador entre em modo de inatividade (bloqueio de tela / suspensão) simulando atividade do usuário.

## Programas

### `mouseJiggler_SgtAlvim.py`
Apenas move o mouse para coordenadas aleatórias da tela em loop, simulando movimento do cursor. Útil para manter a sessão ativa sem alternar janelas.

### `mouseJiggler_AltTAB_SgtAlvim.py`
Além de mover o mouse, também alterna entre as janelas abertas usando `Alt + Tab` um número aleatório de vezes. Simula tanto movimento do mouse quanto troca de contexto entre aplicativos.

### `mouseJiggler_AltTAB_Graph_SgtAlvim.py`
Versão com interface gráfica (janela de controle). Permite escolher quais funções executar (`Alternar telas`, `Mov mini 45s` e/ou `Mover mouse`) por meio de caixas de seleção, sendo que apenas uma entre `Mov mini 45s` e `Mover mouse` pode ficar marcada por vez (`Alternar telas` é independente das demais), e oferece os botões **Iniciar** (inicia a execução conforme as escolhas) e **Parar** (interrompe a execução das funções escolhidas). Quando `Alternar telas` é a única função marcada, ela é executada a cada 30 segundos; quando marcada junto de outra opção, as funções escolhidas são executadas juntas no mesmo intervalo (45 segundos com `Mov mini 45s` e o intervalo configurado com `Mover mouse`). A execução ocorre em segundo plano, mantendo a janela responsiva. No Windows, enquanto a execução estiver ativa, o programa também informa ao sistema (`SetThreadExecutionState`) que a sessão está em uso, impedindo que o monitor seja desligado, que o protetor de tela seja ativado ou que a tela seja bloqueada por inatividade — apenas mover o cursor não é reconhecido pelo Windows como atividade do usuário.

## Requisitos

- Python 3
- `pyautogui` (instale com `pip install pyautogui`)
- Tkinter (geralmente já incluso na instalação padrão do Python)
- (Opcional, para bandeja do sistema) `pystray` e `Pillow` (instale com `pip install pystray Pillow`)

## Uso

Execute o script desejado:

```bash
python mouseJiggler_SgtAlvim.py
python mouseJiggler_AltTAB_SgtAlvim.py
python mouseJiggler_AltTAB_Graph_SgtAlvim.py
```

No script com interface gráfica, marque as funções desejadas (apenas uma entre `Mov mini 45s` e `Mover mouse`) e clique em **Iniciar**; clique em **Parar** para interromper.

## Executáveis

Executáveis Linux (gerados com PyInstaller) são fornecidos em:
- `dist/MouseJiggler-linux-arm64` (arquitetura ARM64, ex.: Raspberry Pi / hosts ARM)
- `dist/MouseJiggler-linux-x86_64` (arquitetura x86_64, ex.: AMD C-60 / Intel/AMD convencionais)

### Como usar o executável no Linux

1. Escolha o binário compatível com sua máquina (arm64 ou x86_64) e garanta permissão de execução:

```bash
chmod +x dist/MouseJiggler-linux-x86_64
```

2. Execute o programa:

```bash
./dist/MouseJiggler-linux-x86_64
```

3. Na janela, marque as funções desejadas (`Alternar telas`, `Mov mini 45s` e/ou `Mover mouse`, sendo `Mov mini 45s` e `Mover mouse` mutuamente exclusivas), ajuste duração/intervalo se quiser, e clique em **Iniciar**. Clique em **Parar** para interromper.

> Observação: cada binário funciona apenas na arquitetura correspondente (arm64 ou x86_64). Se o executável não iniciar, confira a arquitetura com `uname -m` ou use o script Python.

Um executável Windows também é fornecido:
- `dist/MouseJiggler.exe` (x86_64, gerado com PyInstaller via Wine)

Para regenerá-lo, execute `build_windows.bat` em uma máquina Windows (com Python instalado)
ou utilize o workflow do GitHub Actions em `.github/workflows/build-windows.yml`.

## Autor

**CLAUDIO ALVIM DE PAIVA**

Repositório: https://github.com/sgtalvim/MouseJiggler

No executável Windows (`dist/MouseJiggler.exe`), essas informações aparecem em **Propriedades → Detalhes** (Nome da empresa, Direitos autorais e Comentários).

## Observação

Os scripts desativam o `FAILSAFE` do PyAutoGUI. Para encerrar os scripts de linha de comando, use `Ctrl + C`.
