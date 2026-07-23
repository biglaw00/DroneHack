"""
Build script to package HackerBoard Installer into a SINGLE STANDALONE .EXE FILE (--onefile)
"""
import os
import sys
import subprocess
import shutil

project_root = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(project_root, "src")
main_script = os.path.join(src_dir, "hackerboard_installer.py")
output_dir = os.path.join(project_root, "dist")

# Find customtkinter path
import customtkinter
ctk_path = os.path.dirname(customtkinter.__file__)

cmd = [
    sys.executable, "-m", "PyInstaller",
    "--noconfirm",
    "--onefile",
    "--windowed",
    "--name", "HackerBoard_Installer_Single",
    "--add-data", f"{ctk_path};customtkinter/",
    "--add-data", f"{src_dir};src/",
    main_script
]

print("=== Building Single-File Executable (--onefile) ===")
print("Command:", " ".join(cmd))

res = subprocess.run(cmd, cwd=project_root)
if res.returncode == 0:
    single_exe_path = os.path.join(output_dir, "HackerBoard_Installer_Single.exe")
    print("==========================================")
    print(f"[SUCCESS] Single File Executable Built: {single_exe_path}")
    print("==========================================")
else:
    print("[ERROR] Build failed.")
