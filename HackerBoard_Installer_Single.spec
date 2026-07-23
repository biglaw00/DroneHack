# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['C:\\01.DroneHack\\src\\hackerboard_installer.py'],
    pathex=[],
    binaries=[],
    datas=[('C:\\Users\\monck\\AppData\\Local\\Python\\pythoncore-3.14-64\\Lib\\site-packages\\customtkinter', 'customtkinter/'), ('C:\\01.DroneHack\\src', 'src/'), ('C:\\Users\\monck\\OneDrive\\바탕 화면\\프로젝트\\Naviworks - Lab.Cor\\실전사물인터넷보안실무-20260703T015542Z-3-001\\실전사물인터넷보안실무\\Source', 'Source/')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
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
    name='HackerBoard_Installer_Single',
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
)
