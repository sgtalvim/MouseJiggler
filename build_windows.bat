@echo off
REM Build Windows executable for MouseJiggler (run on Windows with Python installed)
python -m pip install --upgrade pyinstaller pyautogui pystray pillow
pyinstaller --onefile --windowed --name MouseJiggler --icon icon.ico --add-data "icon.png;." mouseJiggler_AltTAB_Graph_SgtAlvim.py
echo.
echo Executable created in dist\MouseJiggler.exe
pause