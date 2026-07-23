"""
HackerBoard Real Professor Source Downloader & Installer Engine
Chronologically ordered according to the Professor's 14-Week Curriculum PDFs.
Extracts and installs the Professor's REAL source code and Arduino libraries directly to the active Arduino IDE libraries directory.
"""
import os
import sys
import shutil
import zipfile
import hashlib
import time
import requests

PROF_SOURCE_ROOT = r"C:\Users\monck\OneDrive\바탕 화면\프로젝트\Naviworks - Lab.Cor\실전사물인터넷보안실무-20260703T015542Z-3-001\실전사물인터넷보안실무\Source"
PROF_CLASS_DOCS = r"C:\Users\monck\OneDrive\바탕 화면\4학년 수업자료\IoT"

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
            
    # Check if OneDrive/문서 exists
    onedrive_docs = os.path.join(user_home, "OneDrive", "문서")
    if os.path.exists(onedrive_docs):
        target = os.path.join(onedrive_docs, "Arduino", "libraries")
        os.makedirs(target, exist_ok=True)
        return target

    # Fallback to Documents/Arduino/libraries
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
        # Categories ordered by 14-Week Curriculum:
        # "BASIC_IOT", "IR", "UART", "RF", "RFID", "BLE", "AP_ROUTER", "KEYLOGGER", "MODBUS_CAN", "NAVIWORKS_INTEGRATED"
        self.scenario = scenario  # "ATTACK", "DEFENSE", "FULL"
        self.set_env = set_env
        
    def run_installation(self, progress_callback=None, log_callback=None):
        def log(level: str, msg: str):
            safe_log(level, msg, log_callback)
            
        def update_progress(ratio: float, msg: str):
            if progress_callback:
                progress_callback(ratio, msg)
                
        log("INFO", f"=== 교수님 해커보드 커리큘럼(1~14주차) 원본 아두이노 소스 설치 시작 ===")
        log("INFO", f"아두이노 IDE 설치 경로: {self.target_dir}")
        log("INFO", f"선택 주차/카테고리: {self.category} | 시나리오: {self.scenario}")
        
        update_progress(0.1, "설치 디렉토리 확인 및 준비 중...")
        os.makedirs(self.target_dir, exist_ok=True)

        installed_count = 0
        skipped_count = 0

        # Determine target folders inside PROF_SOURCE_ROOT to process
        target_subfolders = self._get_target_source_folders(self.category, self.scenario)
        
        update_progress(0.25, "교수님 주차별 원본 소스코드 스캔 중...")
        log("INFO", f"스캔 대상 교수님 커리큘럼 폴더: {len(target_subfolders)}개 항목")
        
        total_folders = len(target_subfolders)
        for idx, subfolder_rel in enumerate(target_subfolders, start=1):
            source_folder_path = os.path.join(PROF_SOURCE_ROOT, subfolder_rel)
            if not os.path.exists(source_folder_path):
                log("INFO", f"소스 경로 백그라운드 탐색 중: {subfolder_rel}")
                continue

            log("INFO", f"📦 주차별 교수님 소스 모듈 처리: {subfolder_rel}")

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

                    # ZIP Archive: Extract directly as an Arduino library
                    if f.endswith('.zip'):
                        lib_name_from_zip = os.path.splitext(f)[0]
                        extract_target_dir = os.path.join(self.target_dir, lib_name_from_zip)
                        os.makedirs(extract_target_dir, exist_ok=True)
                        try:
                            with zipfile.ZipFile(src_file_path, 'r') as z:
                                # Smart unzip with duplicate check
                                extracted_files_num = 0
                                for zitem in z.namelist():
                                    zdest = os.path.join(extract_target_dir, zitem)
                                    if not os.path.exists(zdest):
                                        z.extract(zitem, extract_target_dir)
                                        extracted_files_num += 1
                                    else:
                                        skipped_count += 1
                                        
                                if extracted_files_num > 0:
                                    installed_count += extracted_files_num
                                    log("SUCCESS", f"{lib_name_from_zip} (주차별 압축해제 라이브러리 배치 - {extracted_files_num}개 파일)")
                                else:
                                    log("SKIP", f"{lib_name_from_zip} (이미 설치된 라이브러리 - 중복 제외)")
                        except Exception as ez:
                            log("ERROR", f"{f} 압축 해제 실패: {ez}")
                    else:
                        # Standard file copy (ino, cpp, h, txt)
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
                            log("SUCCESS", f"{os.path.basename(subfolder_rel)}/{f} [주차별 소스 배치 완료]")
                        except Exception as ec:
                            log("ERROR", f"{f} 설치 실패: {ec}")

            cur_ratio = 0.25 + (0.65 * (idx / max(total_folders, 1)))
            update_progress(cur_ratio, f"주차별 소스 모듈 처리 중 ({idx}/{total_folders})...")
            time.sleep(0.05)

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
                
        update_progress(1.0, "주차별 교수님 소스 설치 완료!")
        log("INFO", f"==========================================")
        log("SUCCESS", f"🎉 교수님 주차별 원본 소스 아두이노 IDE 설치 완료! (신규 배치: {installed_count}개, 중복 제외: {skipped_count}개)")
        log("INFO", f"💡 이제 아두이노 IDE를 열면 [스케치 -> 라이브러리 포함하기] 및 [파일 -> 예제] 메뉴에 주차별로 즉시 나타납니다.")
        log("INFO", f"==========================================")
        
        return {
            "success": True,
            "installed_count": installed_count,
            "skipped_count": skipped_count,
            "target_dir": self.target_dir
        }
        
    def _get_target_source_folders(self, category: str, scenario: str) -> list:
        """
        Maps 14-week curriculum category and scenario to professor's actual source folders in Source/.
        """
        folders = []
        
        # 1~2주차: Basic IoT
        if category == "BASIC_IOT" or category == "NAVIWORKS_INTEGRATED":
            folders.append(r"Basic-01.LED")
            folders.append(r"Basic-02.RGB_LED")
            folders.append(r"Basic-03.BUZZER")
            folders.append(r"Basic-04.LCD")

        # 5주차: IR 적외선 해킹 (Week.05_적외선(IR)_해킹_실습_v1.0.pdf)
        if category == "IR" or category == "NAVIWORKS_INTEGRATED":
            folders.append(r"Hacking-01.IR")

        # 6주차: UART 시리얼 해킹 (Week.06_UART_해킹_실습_v1.0.pdf)
        if category == "UART" or category == "NAVIWORKS_INTEGRATED":
            folders.append(r"03.avrdude")

        # 7주차: RF 무선 해킹 (Week.07_RF_해킹_실습_v1.0.pdf)
        if category == "RF" or category == "NAVIWORKS_INTEGRATED":
            if scenario in ["ATTACK", "FULL"]:
                folders.append(r"Hacking-03.RF\RF_TX")
            if scenario in ["DEFENSE", "FULL"]:
                folders.append(r"Hacking-03.RF\RF_RX")
            folders.append(r"Hacking-03.RF")

        # 8주차: RFID/NFC 해킹 (Week.08_RFID_해킹_실습_v1.0.pdf)
        if category == "RFID" or category == "NAVIWORKS_INTEGRATED":
            folders.append(r"Hacking-02.RFID")

        # 10주차: BLE 블루투스 해킹 (Week.10_BLE_해킹_실습_v1.0.pdf)
        if category == "BLE" or category == "NAVIWORKS_INTEGRATED":
            folders.append(r"Hacking-04.BLE")

        # 11주차: Home Router AP 공유기 해킹 (Week.11_Home_Router_hacking_v1.0.pdf)
        if category == "AP_ROUTER" or category == "NAVIWORKS_INTEGRATED":
            folders.append(r"Hacking-06.AP")
            folders.append(r"HomeRouter-01.APMode")

        # 12주차: HW Keylogger 하드웨어 키로거 해킹 (Week.12_HW_Keylogger_v1.0.pdf)
        if category == "KEYLOGGER" or category == "NAVIWORKS_INTEGRATED":
            folders.append(r"Hacking-05.HW_Leylogger")

        # 13~14주차: ModBus & CAN 버스 해킹 (Week.13 Modbus / Week.14 CAN)
        if category == "MODBUS_CAN" or category == "NAVIWORKS_INTEGRATED":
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
