# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['mouseJiggler_AltTAB_Graph_SgtAlvim.py'],
    pathex=[],
    binaries=[('/tmp/pyx86/python/lib/libtcl9.0.so', '.'), ('/tmp/pyx86/python/lib/libtcl9tk9.0.so', '.')],
    datas=[('icone.png', '.'), ('/tmp/pyx86/python/lib/tcl9.0', 'tcl9.0'), ('/tmp/pyx86/python/lib/tk9.0', 'tk9.0')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=['rthook_tcl.py'],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='MouseJiggler-linux-x86_64',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['icon.ico'],
)
