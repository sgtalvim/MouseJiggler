# Mouse Jiggler - SgtAlvim

![Mouse Jiggler](icone.png)

[Portuguese version](README.md)

A set of Python scripts that prevent the computer from entering idle mode (screen lock / sleep) by simulating user activity.

## Programs

### `mouseJiggler_SgtAlvim.py`
Only moves the mouse to random screen coordinates in a loop, simulating cursor movement. Useful to keep the session active without switching windows.

### `mouseJiggler_AltTAB_SgtAlvim.py`
In addition to moving the mouse, it also switches between open windows using `Alt + Tab` a random number of times. Simulates both mouse movement and context switching between applications.

### `mouseJiggler_AltTAB_Graph_SgtAlvim.py`
Version with a graphical interface (control window). Lets you choose which functions to run (`mover mouse` and/or `alternar telas`) through checkboxes, and provides the **Start** (starts execution according to the choices) and **Stop** (stops execution of the chosen functions) buttons. Execution runs in the background, keeping the window responsive.

## Requirements

- Python 3
- `pyautogui` (install with `pip install pyautogui`)
- Tkinter (usually already included in the standard Python installation)
- (Optional, for system tray) `pystray` and `Pillow` (install with `pip install pystray Pillow`)

## Usage

Run the desired script:

```bash
python mouseJiggler_SgtAlvim.py
python mouseJiggler_AltTAB_SgtAlvim.py
python mouseJiggler_AltTAB_Graph_SgtAlvim.py
```

In the graphical interface script, check the desired functions and click **Start**; click **Stop** to interrupt.

## Executables

Linux executables (generated with PyInstaller) are provided in:
- `dist/MouseJiggler-linux-arm64` (ARM64 architecture, e.g.: Raspberry Pi / ARM hosts)
- `dist/MouseJiggler-linux-x86_64` (x86_64 architecture, e.g.: AMD C-60 / conventional Intel/AMD)

### How to use the executable on Linux

1. Choose the binary compatible with your machine (arm64 or x86_64) and ensure execute permission:

```bash
chmod +x dist/MouseJiggler-linux-x86_64
```

2. Run the program:

```bash
./dist/MouseJiggler-linux-x86_64
```

3. In the window, check the desired functions (`mover mouse` and/or `alternar telas`), adjust duration/interval if desired, and click **Start**. Click **Stop** to interrupt.

> Note: the binary was generated on the arm64 architecture. On x86_64 machines, regenerate with PyInstaller or use the Python scripts.

A Windows executable is also provided in `dist/MouseJiggler.exe` (generated with PyInstaller via Wine).
To regenerate it, run `build_windows.bat` on a Windows machine (with Python installed)
or use the GitHub Actions workflow in `.github/workflows/build-windows.yml`.

## Note

The scripts disable PyAutoGUI's `FAILSAFE`. To terminate the command-line scripts, use `Ctrl + C`.
