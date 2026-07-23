Set WshShell = CreateObject("WScript.Shell")
WshShell.Run "python """ & WshShell.CurrentDirectory & "\src\wizard_installer.py""", 0, False