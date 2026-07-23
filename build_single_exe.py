"""
Build script to package HackerBoard STEP-BY-STEP SETUP WIZARD into a 100% SELF-CONTAINED SINGLE STANDALONE .EXE FILE (--onefile)
"""
import os
import sys
import subprocess
import shutil

project_root = os.path.dirname(os.path.abspath(__file__))
src_dir = os.path.join(project_root, "src")
main_script = os.path.join(src_dir, "wizard_installer.py")
output_dir = os.path.join(project_root, "dist")

prof_source_path = r"C:\Users\monck\OneDrive\바탕 화면\프로젝트\Naviworks - Lab.Cor\실전사물인터넷보안실무-20260703T015542Z-3-001\실전사물인터넷보안실무\Source"

import customtkinter
ctk_path = os.path.dirname(customtkinter.__file__)

cmd = [
    sys.executable, "-m", "PyInstaller",
    "--noconfirm",
    "--onefile",
    "--windowed",
    "--name", "HackerBoard_Setup_Wizard",
    "--add-data", f"{ctk_path};customtkinter/",
    "--add-data", f"{src_dir};src/",
    "--add-data", f"{prof_source_path};Source/",
    main_script
]

print("=== Building Step-by-Step Setup Wizard Standalone Executable ===")
print("Command:", " ".join(cmd))

res = subprocess.run(cmd, cwd=project_root)
if res.returncode == 0:
    single_exe_path = os.path.join(output_dir, "HackerBoard_Setup_Wizard.exe")
    print("==========================================")
    print(f"[SUCCESS] Setup Wizard Executable Built: {single_exe_path}")
    print(f"[FILE SIZE]: {os.path.getsize(single_exe_path) / (1024*1024):.2f} MB")
    print("==========================================")
else:
    print("[ERROR] Build failed.")
