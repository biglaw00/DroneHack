@echo off
title HackerBoard Installer Runner
echo Starting HackerBoard Library Installer GUI...
set PATH=%LOCALAPPDATA%\Python\pythoncore-3.14-64;%LOCALAPPDATA%\Python\pythoncore-3.14-64\Scripts;%PATH%
python src\hackerboard_installer.py
pause
