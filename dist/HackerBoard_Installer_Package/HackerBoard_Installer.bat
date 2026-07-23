@echo off
chcp 65001 > nul
title HackerBoard Professor Source Installer
echo ==================================================
echo HackerBoard 14-Week Professor Source Installer
echo ==================================================
echo Starting GUI Installer...

set PYTHON_CMD=python
where python >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    set PYTHON_CMD="C:\Users\monck\AppData\Local\Python\pythoncore-3.14-64\python.exe"
)

%PYTHON_CMD% "%~dp0src\hackerboard_installer.py"
