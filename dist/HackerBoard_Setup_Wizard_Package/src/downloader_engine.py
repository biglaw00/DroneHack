"""
HackerBoard Real Professor Source Downloader & Installer Engine
Chronologically ordered according to the Professor's 14-Week Curriculum PDFs.
Auto-formats all installed folders into 100% compliant Arduino IDE libraries with library.properties and examples/ structure.
Auto-detects embedded source files inside PyInstaller bundle (sys._MEIPASS) for 100% offline standalone distribution.
"""
import os
import sys
import shutil
import zipfile
import hashlib
import time
import requests

# Determine Professor Source Directory
LOCAL_PROF_SOURCE_ROOT = r"C:\Users\monck\OneDrive\바탕 화면\프로젝트\Naviworks - Lab.Cor\실전사물인터넷보안실무-20260703T015542Z-3-001\실전사물인터넷보안실무\Source"

def get_professor_source_root() -> str:
    """
    Returns the absolute path to the professor's source directory.
    Checks PyInstaller runtime directory (sys._MEIPASS) first for standalone .exe distribution.
    """
    if hasattr(sys, '_MEIPASS'):
        embedded_source = os.path.join(sys._MEIPASS, "Source")
        if os.path.exists(embedded_source):
            return embedded_source

    # Check local fallback path
    if os.path.exists(LOCAL_PROF_SOURCE_ROOT):
        return LOCAL_PROF_SOURCE_ROOT

    # Check relative Source folder in executable directory
    exe_dir = os.path.dirname(os.path.abspath(sys.argv[0]))
    rel_source = os.path.join(exe_dir, "Source")
    if os.path.exists(rel_source):
        return rel_source

    return LOCAL_PROF_SOURCE_ROOT

def detect_arduino_libraries_path() -> str:
    """
    Auto-detects the active Arduino libraries directory on Windows.
    Prioritizes OneDrive/문서/Arduino/libraries if present.
    """
    user_home = os.path.expanduser("~")
    candidates = [
        os.path.join(user_home, "OneDrive", "문서", "Arduino", "libraries"),
        os.path.join(user_home, "OneDrive", "Documents", "Arduino", "libraries"),
        os.path.join(user_home, "Documents", "Arduino", "libraries"),
        os.path.join(user_home, "문서", "Arduino", "libraries"),
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
            
    onedrive_docs = os.path.join(user_home, "OneDrive", "문서")
    if os.path.exists(onedrive_docs):
        target = os.path.join(onedrive_docs, "Arduino", "libraries")
        os.makedirs(target, exist_ok=True)
        return target

    docs_target = os.path.join(user_home, "Documents", "Arduino", "libraries")
    os.makedirs(docs_target, exist_ok=True)
    return docs_target

def safe_log(level: str, msg: str, log_callback=None):
    if log_callback:
        log_callback(level, msg)
    try:
        print(f"[{level}] {msg}")
    except UnicodeEncodeError:
        safe_msg = msg.encode('ascii', errors='ignore').decode('ascii')
        print(f"[{level}] {safe_msg}")

class HackerBoardInstallerEngine:
    def __init__(self, target_dir: str, category: str, scenario: str, set_env: bool = True):
        self.target_dir = os.path.abspath(target_dir)
        self.category = category  
        # Categories: "BASIC_IOT", "IR", "UART", "RF", "RFID", "BLE", "AP_ROUTER", "KEYLOGGER", "MODBUS_CAN", "NAVIWORKS_INTEGRATED"
        self.scenario = scenario  # "ATTACK", "DEFENSE", "FULL"
        self.set_env = set_env
        self.prof_source_root = get_professor_source_root()
        
    def run_installation(self, progress_callback=None, log_callback=None):
        def log(level: str, msg: str):
            safe_log(level, msg, log_callback)
            
        def update_progress(ratio: float, msg: str):
            if progress_callback:
                progress_callback(ratio, msg)
                
        scenario_title = "공격 모듈" if self.scenario == "ATTACK" else ("방어 모듈" if self.scenario == "DEFENSE" else "전체 모듈")
        log("INFO", f"=== 교수님 14주차 실무 소스 설치 시작 ({scenario_title}) ===")
        log("INFO", f"교수님 소스 보관 경로: {self.prof_source_root}")
        log("INFO", f"아두이노 IDE 설치 경로: {self.target_dir}")
        log("INFO", f"선택 주차/카테고리: {self.category} | 선택 시나리오: {scenario_title}")
        
        update_progress(0.1, "설치 디렉토리 확인 및 준비 중...")
        os.makedirs(self.target_dir, exist_ok=True)

        installed_count = 0
        skipped_count = 0

        # Determine target folders inside prof_source_root to process
        target_subfolders = self._get_target_source_folders(self.category, self.scenario)
        
        update_progress(0.25, f"교수님 소스코드 ({scenario_title}) 스캔 중...")
        log("INFO", f"스캔 대상 모듈 항목: {len(target_subfolders)}개 폴더/파일 세트")
        
        total_folders = len(target_subfolders)
        for idx, subfolder_rel in enumerate(target_subfolders, start=1):
            source_folder_path = os.path.join(self.prof_source_root, subfolder_rel)
            if not os.path.exists(source_folder_path):
                log("INFO", f"소스 경로 스캔: {subfolder_rel}")
                continue

            log("INFO", f"📦 [{scenario_title}] 모듈 처리: {subfolder_rel}")

            for root, dirs, files in os.walk(source_folder_path):
                rel_from_sub = os.path.relpath(root, source_folder_path)
                
                # Determine target destination inside Arduino/libraries/
                if rel_from_sub == ".":
                    dest_dir = os.path.join(self.target_dir, os.path.basename(subfolder_rel))
                else:
                    dest_dir = os.path.join(self.target_dir, os.path.basename(subfolder_rel), rel_from_sub)
                    
                os.makedirs(dest_dir, exist_ok=True)

                for f in files:
                    src_file_path = os.path.join(root, f)
                    dest_file_path = os.path.join(dest_dir, f)

                    # Filter files inside zip archives if scenario is ATTACK or DEFENSE
                    if f.endswith('.zip'):
                        lib_name_from_zip = os.path.splitext(f)[0]
                        
                        # Apply scenario filter to ZIP files if applicable
                        if self.scenario == "ATTACK" and "DEF" in f.upper():
                            log("SKIP", f"{f} (방어용 ZIP 파일 - 공격 전용 선택으로 제외)")
                            skipped_count += 1
                            continue
                        elif self.scenario == "DEFENSE" and "ATT" in f.upper():
                            log("SKIP", f"{f} (공격용 ZIP 파일 - 방어 전용 선택으로 제외)")
                            skipped_count += 1
                            continue

                        extract_target_dir = os.path.join(self.target_dir, lib_name_from_zip)
                        os.makedirs(extract_target_dir, exist_ok=True)
                        try:
                            with zipfile.ZipFile(src_file_path, 'r') as z:
                                extracted_files_num = 0
                                for zitem in z.namelist():
                                    # Filter inside zip
                                    zitem_upper = zitem.upper()
                                    if self.scenario == "ATTACK" and ("DEF" in zitem_upper or "RECEIVE" in zitem_upper or "READ" in zitem_upper):
                                        continue
                                    if self.scenario == "DEFENSE" and ("ATT" in zitem_upper or "SEND" in zitem_upper or "WRITE" in zitem_upper):
                                        continue

                                    zdest = os.path.join(extract_target_dir, zitem)
                                    if not os.path.exists(zdest):
                                        z.extract(zitem, extract_target_dir)
                                        extracted_files_num += 1
                                    else:
                                        skipped_count += 1
                                        
                                if extracted_files_num > 0:
                                    installed_count += extracted_files_num
                                    log("SUCCESS", f"{lib_name_from_zip} ({scenario_title} 라이브러리 압축해제 - {extracted_files_num}개 파일)")
                                else:
                                    log("SKIP", f"{lib_name_from_zip} (이미 설치된 동일 라이브러리 - 중복 제외)")
                        except Exception as ez:
                            log("ERROR", f"{f} 압축 해제 실패: {ez}")
                    else:
                        # Standard file copy with ATTACK / DEFENSE filtering
                        f_upper = f.upper()
                        if self.scenario == "ATTACK" and ("DEF" in f_upper or "RECEIVE" in f_upper or "READ" in f_upper):
                            log("SKIP", f"{f} (방어 소스 - 공격 전용 선택으로 제외)")
                            skipped_count += 1
                            continue
                        if self.scenario == "DEFENSE" and ("ATT" in f_upper or "SEND" in f_upper or "WRITE" in f_upper):
                            log("SKIP", f"{f} (공격 소스 - 방어 전용 선택으로 제외)")
                            skipped_count += 1
                            continue

                        if os.path.exists(dest_file_path):
                            existing_size = os.path.getsize(dest_file_path)
                            new_size = os.path.getsize(src_file_path)
                            if existing_size == new_size:
                                log("SKIP", f"{os.path.basename(subfolder_rel)}/{f} (동일 파일 존재함 - 중복 설치 제외)")
                                skipped_count += 1
                                continue
                            else:
                                log("INFO", f"{os.path.basename(subfolder_rel)}/{f} (기존 파일 업데이트)")

                        try:
                            shutil.copy2(src_file_path, dest_file_path)
                            installed_count += 1
                            log("SUCCESS", f"{os.path.basename(subfolder_rel)}/{f} [{scenario_title} 소스 설치 완료]")
                        except Exception as ec:
                            log("ERROR", f"{f} 설치 실패: {ec}")

            cur_ratio = 0.25 + (0.6 * (idx / max(total_folders, 1)))
            update_progress(cur_ratio, f"주차별 소스 모듈 처리 중 ({idx}/{total_folders})...")
            time.sleep(0.05)

        # Post-Processing: Standardize all installed folders into 100% compliant Arduino IDE libraries
        update_progress(0.88, "아두이노 IDE 표준 라이브러리 규격(library.properties 및 examples 구조) 자동 변환 중...")
        log("INFO", "🛠️ 아두이노 IDE 예제 메뉴[파일 -> 예제] 인식용 표준 라이브러리 구조 자동 변환 시작")
        formatted_libs = self._standardize_all_arduino_libraries(log)

        update_progress(0.95, "윈도우 시스템 환경 변수 세팅 중...")
        if self.set_env:
            try:
                import env_configurator
            except ImportError:
                from src import env_configurator
                
            env_res = env_configurator.configure_hackerboard_env(self.target_dir)
            if env_res["home_set"]:
                log("SUCCESS", f"환경변수 HACKERBOARD_HOME = {self.target_dir} 등록 완료!")
            if env_res["path_set"]:
                log("SUCCESS", f"시스템 PATH 에 '{self.target_dir}' 등록 완료!")
                
        update_progress(1.0, "주차별 소스 설치 및 아두이노 IDE 메뉴 등록 완료!")
        log("INFO", f"==========================================")
        log("SUCCESS", f"🎉 교수님 소스 ({scenario_title}) 아두이노 IDE 설치 및 메뉴 인식 등록 완료!")
        log("INFO", f"✨ 총 {len(formatted_libs)}개 아두이노 라이브러리가 [스케치 -> 라이브러리 포함하기] 및 [파일 -> 예제] 메뉴에 완벽히 등록되었습니다.")
        log("INFO", f"💡 설치 및 인식 등록된 아두이노 라이브러리 목록:")
        for libname in formatted_libs[:12]:
            log("SUCCESS", f"  - {libname}")
        if len(formatted_libs) > 12:
            log("INFO", f"  ...외 {len(formatted_libs)-12}개 라이브러리 추가됨")
        log("INFO", f"==========================================")
        
        return {
            "success": True,
            "installed_count": installed_count,
            "skipped_count": skipped_count,
            "target_dir": self.target_dir,
            "formatted_libs": formatted_libs
        }
        
    def _standardize_all_arduino_libraries(self, log_func) -> list:
        """
        Scans all top-level folders inside target_dir and converts them to 100% valid Arduino IDE libraries:
        1. Generates library.properties if missing.
        2. Organizes sketch subfolders or root .ino files into examples/<SketchName>/<SketchName>.ino
        """
        formatted_libs = []
        if not os.path.exists(self.target_dir):
            return formatted_libs

        for item in os.listdir(self.target_dir):
            item_path = os.path.join(self.target_dir, item)
            if not os.path.isdir(item_path):
                continue
                
            clean_lib_name = item.replace(".", "_").replace("-", "_")

            # 1. Create library.properties if missing
            prop_path = os.path.join(item_path, "library.properties")
            if not os.path.exists(prop_path):
                prop_content = f"""name={item}
version=1.0.0
author=Prof_IoT_Security
maintainer=Prof_IoT_Security
sentence=Naviworks-LabCOR IoT Security Coursework Library ({item})
paragraph=Official coursework library for HackerBoard. Recognized in Arduino IDE File -> Examples and Sketch -> Include Library.
category=Security
url=https://github.com/biglaw00/DroneHack
architectures=*
"""
                try:
                    with open(prop_path, "w", encoding="utf-8") as f:
                        f.write(prop_content)
                except Exception as ep:
                    safe_log("ERROR", f"library.properties 생성 실패 ({item}): {ep}", log_func)

            # 2. Check for sketches inside root or subfolders and move into examples/
            examples_dir = os.path.join(item_path, "examples")
            
            # Walk top level of item_path to locate .ino sketches
            for root, dirs, files in os.walk(item_path):
                # Don't recurse into existing examples/ directory
                rel_root = os.path.relpath(root, item_path)
                if rel_root.startswith("examples"):
                    continue

                for f in files:
                    if f.endswith(".ino"):
                        sketch_name = os.path.splitext(f)[0]
                        sketch_dest_dir = os.path.join(examples_dir, sketch_name)
                        os.makedirs(sketch_dest_dir, exist_ok=True)

                        src_ino = os.path.join(root, f)
                        dest_ino = os.path.join(sketch_dest_dir, f)

                        if not os.path.exists(dest_ino):
                            try:
                                shutil.copy2(src_ino, dest_ino)
                            except Exception as ecp:
                                safe_log("ERROR", f"예제 .ino 복사 실패 ({f}): {ecp}", log_func)

                        # Also copy header/cpp files in the same subfolder into examples/<SketchName>/
                        if root != item_path:
                            for sub_f in os.listdir(root):
                                sub_fp = os.path.join(root, sub_f)
                                sub_dest = os.path.join(sketch_dest_dir, sub_f)
                                if os.path.isfile(sub_fp) and not os.path.exists(sub_dest):
                                    try:
                                        shutil.copy2(sub_fp, sub_dest)
                                    except Exception:
                                        pass

            formatted_libs.append(item)
            
        return formatted_libs

    def _get_target_source_folders(self, category: str, scenario: str) -> list:
        """
        Maps 14-week curriculum category and scenario (ATTACK / DEFENSE / FULL) to professor's actual source folders.
        """
        folders = []
        
        # 1~2주차: Basic IoT (기초실습: LED, RGB, Buzzer, LCD) - 공통
        if category == "BASIC_IOT" or category == "NAVIWORKS_INTEGRATED":
            folders.append(r"Basic-01.LED")
            folders.append(r"Basic-02.RGB_LED")
            folders.append(r"Basic-03.BUZZER")
            folders.append(r"Basic-04.LCD")

        # 5주차: IR 적외선 해킹
        if category == "IR" or category == "NAVIWORKS_INTEGRATED":
            if scenario == "ATTACK":
                folders.append(r"Hacking-01.IR\Remote_IR_EX_ATT")
            elif scenario == "DEFENSE":
                folders.append(r"Hacking-01.IR\Remote_IR_EX_DEF.zip")
            else: # FULL
                folders.append(r"Hacking-01.IR")

        # 6주차: UART 시리얼 해킹
        if category == "UART" or category == "NAVIWORKS_INTEGRATED":
            folders.append(r"03.avrdude")

        # 7주차: RF 무선 해킹
        if category == "RF" or category == "NAVIWORKS_INTEGRATED":
            if scenario == "ATTACK":
                folders.append(r"Hacking-03.RF\RF_TX")
            elif scenario == "DEFENSE":
                folders.append(r"Hacking-03.RF\RF_RX")
                folders.append(r"Hacking-03.RF\VirtualWire.zip")
            else: # FULL
                folders.append(r"Hacking-03.RF")

        # 8주차: RFID/NFC 해킹
        if category == "RFID" or category == "NAVIWORKS_INTEGRATED":
            folders.append(r"Hacking-02.RFID")

        # 10주차: BLE 블루투스 해킹
        if category == "BLE" or category == "NAVIWORKS_INTEGRATED":
            if scenario == "ATTACK":
                folders.append(r"Hacking-04.BLE\BLE_SENSOR_AT")
                folders.append(r"Hacking-04.BLE\BLE_SENSOR_send")
            elif scenario == "DEFENSE":
                folders.append(r"Hacking-04.BLE\BLE_SENSOR_receive")
            else: # FULL
                folders.append(r"Hacking-04.BLE")

        # 11주차: Home Router AP 공유기 해킹
        if category == "AP_ROUTER" or category == "NAVIWORKS_INTEGRATED":
            if scenario == "ATTACK":
                folders.append(r"Hacking-06.AP\Home_Router")
            elif scenario == "DEFENSE":
                folders.append(r"HomeRouter-01.APMode")
            else: # FULL
                folders.append(r"Hacking-06.AP")
                folders.append(r"HomeRouter-01.APMode")

        # 12주차: HW Keylogger 하드웨어 키로거 해킹
        if category == "KEYLOGGER" or category == "NAVIWORKS_INTEGRATED":
            folders.append(r"Hacking-05.HW_Leylogger")

        # 13~14주차: ModBus & CAN 버스 해킹
        if category == "MODBUS_CAN" or category == "NAVIWORKS_INTEGRATED":
            if scenario == "ATTACK":
                folders.append(r"Hacking-07.ModBus")
            elif scenario == "DEFENSE":
                folders.append(r"Hacking-08.CAN_Hack")
            else: # FULL
                folders.append(r"Hacking-07.ModBus")
                folders.append(r"Hacking-08.CAN_Hack")

        # Deduplicate folder list
        seen = set()
        dedup = []
        for f in folders:
            if f not in seen:
                seen.add(f)
                dedup.append(f)
                
        return dedup
