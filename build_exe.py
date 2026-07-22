"""
PyInstaller Auto-Build Script for HackerBoard Installer
Bundles CustomTkinter, downloader engine, and env configurator into a single executable.
"""
import os
import sys
import subprocess
import shutil

def build_executable():
    print("=== HackerBoard Installer .exe Build Process ===")
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    src_dir = os.path.join(current_dir, "src")
    main_script = os.path.join(src_dir, "hackerboard_installer.py")
    
    # Locate CustomTkinter directory for data inclusion
    import customtkinter
    ctk_path = os.path.dirname(customtkinter.__file__)
    
    cmd = [
        sys.executable,
        "-m", "PyInstaller",
        "--noconfirm",
        "--onedir",  # fast loading directory or single executable
        "--windowed", # No black CMD window
        "--name", "HackerBoard_Installer",
        "--add-data", f"{ctk_path};customtkinter/",
        "--add-data", f"{src_dir};src/",
        main_script
    ]
    
    print("Running command:", " ".join(cmd))
    result = subprocess.run(cmd, cwd=current_dir)
    
    if result.returncode == 0:
        print("\n==========================================")
        print("[SUCCESS] .exe Build Complete! Output path:")
        print(os.path.join(current_dir, "dist", "HackerBoard_Installer", "HackerBoard_Installer.exe"))
        print("==========================================")
    else:
        print("[ERROR] Build failed. Check error code.")

if __name__ == "__main__":
    build_executable()
