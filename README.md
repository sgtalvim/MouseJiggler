# Mouse Jiggler - SgtAlvim

![Mouse Jiggler](icone.png)

[English version](README.en.md)

Conjunto de scripts em Python que evitam que o computador entre em modo de inatividade (bloqueio de tela / suspensão) simulando atividade do usuário.

## Programas

### `mouseJiggler_SgtAlvim.py`
Apenas move o mouse para coordenadas aleatórias da tela em loop, simulando movimento do cursor. Útil para manter a sessão ativa sem alternar janelas.

### `mouseJiggler_AltTAB_SgtAlvim.py`
Além de mover o mouse, também alterna entre as janelas abertas usando `Alt + Tab` um número aleatório de vezes. Simula tanto movimento do mouse quanto troca de contexto entre aplicativos.

### `mouseJiggler_AltTAB_Graph_SgtAlvim.py`
Versão com interface gráfica (janela de controle). Permite escolher quais funções executar (`mover mouse` e/ou `alternar telas`) por meio de caixas de seleção, e oferece os botões **Iniciar** (inicia a execução conforme as escolhas) e **Parar** (interrompe a execução das funções escolhidas). A execução ocorre em segundo plano, mantendo a janela responsiva.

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

No script com interface gráfica, marque as funções desejadas e clique em **Iniciar**; clique em **Parar** para interromper.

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

3. Na janela, marque as funções desejadas (`mover mouse` e/ou `alternar telas`), ajuste duração/intervalo se quiser, e clique em **Iniciar**. Clique em **Parar** para interromper.

> Observação: o binário foi gerado na arquitetura arm64. Em máquinas x86_64, gere novamente com PyInstaller ou use os scripts Python.

Um executável Windows também é fornecido em `dist/MouseJiggler.exe` (gerado com PyInstaller via Wine).
Para regenerar, execute `build_windows.bat` em uma máquina Windows (com Python instalado)
ou utilize o workflow do GitHub Actions em `.github/workflows/build-windows.yml`.

## Observação

Os scripts desativam o `FAILSAFE` do PyAutoGUI. Para encerrar os scripts de linha de comando, use `Ctrl + C`.