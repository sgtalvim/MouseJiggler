# Mouse Jiggler - SgtAlvim

<p align="center"><img src="icone.png" alt="Mouse Jiggler"></p>

[Portuguese version](README.md)

A set of Python scripts that prevent the computer from entering idle mode (screen lock / sleep) by simulating user activity.

## Programs

### `mouseJiggler_SgtAlvim.py`
Only moves the mouse to random screen coordinates in a loop, simulating cursor movement. Useful to keep the session active without switching windows.

### `mouseJiggler_AltTAB_SgtAlvim.py`
In addition to moving the mouse, it also switches between open windows using `Alt + Tab` a random number of times. Simulates both mouse movement and context switching between applications.

### `mouseJiggler_AltTAB_Graph_SgtAlvim.py`
Version with a graphical interface (control window). Lets you choose which functions to run (`Alternar telas`, `Mov mini 45s` and/or `Mover mouse`) through checkboxes, where only one of `Mov mini 45s` and `Mover mouse` can be checked at a time (`Alternar telas` is independent of the others), and provides the **Start** (starts execution according to the choices) and **Stop** (stops execution of the chosen functions) buttons. When `Alternar telas` is the only checked function, it runs every 30 seconds; when checked together with another option, the chosen functions run together on the same interval (45 seconds with `Mov mini 45s`, and the configured interval with `Mover mouse`). Execution runs in the background, keeping the window responsive. On Windows, while execution is active, the program also tells the system (`SetThreadExecutionState`) that the session is in use, preventing the monitor from turning off, the screen saver from starting or the screen from locking due to inactivity — moving the cursor alone is not recognized by Windows as user activity.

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

In the graphical interface script, check the desired functions (only one between `Mov mini 45s` and `Mover mouse`) and click **Start**; click **Stop** to interrupt.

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

3. In the window, check the desired functions (`Alternar telas`, `Mov mini 45s` and/or `Mover mouse`, with `Mov mini 45s` and `Mover mouse` being mutually exclusive), adjust duration/interval if desired, and click **Start**. Click **Stop** to interrupt.

> Note: each binary only works on its corresponding architecture (arm64 or x86_64). If the executable does not start, check the architecture with `uname -m` or use the Python script.

A Windows executable is also provided:
- `dist/MouseJiggler.exe` (x86_64, generated with PyInstaller via Wine)

To regenerate it, run `build_windows.bat` on a Windows machine (with Python installed)
or use the GitHub Actions workflow in `.github/workflows/build-windows.yml`.

## Author

**CLAUDIO ALVIM DE PAIVA**

Repository: https://github.com/sgtalvim/MouseJiggler

In the Windows executable (`dist/MouseJiggler.exe`), this information appears under **Properties → Details** (Company name, Copyright and Comments).

## Note

The scripts disable PyAutoGUI's `FAILSAFE`. To terminate the command-line scripts, use `Ctrl + C`.
