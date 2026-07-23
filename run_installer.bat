@echo off
chcp 65001 > nul
title HackerBoard Installer Launcher
echo ==================================================
echo HackerBoard 14-Week Professor Source Installer Launcher
echo ==================================================
echo.

set PYTHON_CMD=python
where python >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [WARNING] System python not found in PATH. Trying local Python...
    set PYTHON_CMD="C:\Users\monck\AppData\Local\Python\pythoncore-3.14-64\python.exe"
)

echo Starting HackerBoard GUI App...
%PYTHON_CMD% "%~dp0src\hackerboard_installer.py"
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo Press any key to exit...
    pause > nul
)
