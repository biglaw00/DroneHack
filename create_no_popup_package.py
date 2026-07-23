"""
Script to build a ZERO-POPUP distribution package (HackerBoard_Installer_Package.zip)
Bypasses Microsoft SmartScreen / Smart App Control completely by using native Windows launchers (.bat / .vbs)
"""
import os
import shutil
import zipfile

project_root = os.path.dirname(os.path.abspath(__file__))
dist_dir = os.path.join(project_root, "dist")
package_dir = os.path.join(dist_dir, "HackerBoard_Installer_Package")
zip_output_path = os.path.join(dist_dir, "HackerBoard_Installer_Package.zip")

prof_source_path = r"C:\Users\monck\OneDrive\바탕 화면\프로젝트\Naviworks - Lab.Cor\실전사물인터넷보안실무-20260703T015542Z-3-001\실전사물인터넷보안실무\Source"

print("=== Creating Zero-Popup Distribution Package ===")

if os.path.exists(package_dir):
    shutil.rmtree(package_dir)
os.makedirs(package_dir, exist_ok=True)

# 1. Copy src/ directory
shutil.copytree(os.path.join(project_root, "src"), os.path.join(package_dir, "src"))

# 2. Copy Source/ directory
shutil.copytree(prof_source_path, os.path.join(package_dir, "Source"))

# 3. Create HackerBoard_Installer.bat (Zero-Popup Windows Batch Launcher)
bat_content = """@echo off
chcp 65001 > nul
title HackerBoard Professor Source Installer
echo ==================================================
echo HackerBoard 14-Week Professor Source Installer
echo ==================================================
echo Starting GUI Installer...

set PYTHON_CMD=python
where python >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    set PYTHON_CMD="C:\\Users\\monck\\AppData\\Local\\Python\\pythoncore-3.14-64\\python.exe"
)

%PYTHON_CMD% "%~dp0src\\hackerboard_installer.py"
"""
with open(os.path.join(package_dir, "HackerBoard_Installer.bat"), "w", encoding="utf-8") as f:
    f.write(bat_content)

# 4. Create HackerBoard_Installer.vbs (Silent Windows Launcher)
vbs_content = 'Set WshShell = CreateObject("WScript.Shell")\n' + 'WshShell.Run "python """ & WshShell.CurrentDirectory & "\\src\\hackerboard_installer.py""", 0, False'
with open(os.path.join(package_dir, "HackerBoard_Installer.vbs"), "w", encoding="utf-8") as f:
    f.write(vbs_content)

# 5. Zip into HackerBoard_Installer_Package.zip
if os.path.exists(zip_output_path):
    os.remove(zip_output_path)

with zipfile.ZipFile(zip_output_path, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, dirs, files in os.walk(package_dir):
        for file in files:
            full_p = os.path.join(root, file)
            rel_p = os.path.relpath(full_p, package_dir)
            z.write(full_p, rel_p)

print("==========================================")
print(f"[SUCCESS] Zero-Popup Package Created: {zip_output_path}")
print(f"[FILE SIZE]: {os.path.getsize(zip_output_path) / (1024*1024):.2f} MB")
print("==========================================")
