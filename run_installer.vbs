Set WshShell = CreateObject("WScript.Shell")
WshShell.Run "python """ & WshShell.CurrentDirectory & "\src\hackerboard_installer.py""", 0, False
