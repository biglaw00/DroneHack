"""
HackerBoard Environment Variable Configurator
Configures Windows user environment variables (HACKERBOARD_HOME & PATH)
"""
import os
import sys
import winreg

def set_user_environment_variable(name: str, value: str) -> bool:
    """
    Sets a user environment variable using Windows Registry.
    """
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Environment", 0, winreg.KEY_ALL_ACCESS)
        winreg.SetValueEx(key, name, 0, winreg.REG_SZ, value)
        winreg.CloseKey(key)
        
        # Broadcast environment change to system
        os.system(f'setx {name} "{value}" >nul 2>&1')
        return True
    except Exception as e:
        print(f"Error setting env var {name}: {e}")
        return False

def add_to_user_path(directory_path: str) -> bool:
    """
    Appends directory_path to the user's PATH environment variable if not already present.
    """
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Environment", 0, winreg.KEY_ALL_ACCESS)
        try:
            current_path, _ = winreg.QueryValueEx(key, "Path")
        except FileNotFoundError:
            current_path = ""
        
        paths = [p.strip() for p in current_path.split(";") if p.strip()]
        norm_target = os.path.normpath(directory_path).lower()
        
        if any(os.path.normpath(p).lower() == norm_target for p in paths):
            winreg.CloseKey(key)
            return True  # Already present
            
        new_path = current_path + (";" if current_path and not current_path.endswith(";") else "") + directory_path
        winreg.SetValueEx(key, "Path", 0, winreg.REG_EXPAND_SZ, new_path)
        winreg.CloseKey(key)
        
        os.system(f'setx PATH "{new_path}" >nul 2>&1')
        return True
    except Exception as e:
        print(f"Error adding to PATH: {e}")
        return False

def configure_hackerboard_env(install_dir: str) -> dict:
    """
    Configures HACKERBOARD_HOME and updates PATH with install_dir and install_dir/bin.
    """
    results = {
        "home_set": False,
        "path_set": False,
        "install_dir": install_dir
    }
    
    install_dir = os.path.abspath(install_dir)
    bin_dir = os.path.join(install_dir, "bin")
    
    # Create directories if needed
    os.makedirs(install_dir, exist_ok=True)
    os.makedirs(bin_dir, exist_ok=True)
    
    results["home_set"] = set_user_environment_variable("HACKERBOARD_HOME", install_dir)
    
    path_success_1 = add_to_user_path(install_dir)
    path_success_2 = add_to_user_path(bin_dir)
    results["path_set"] = path_success_1 and path_success_2
    
    return results
