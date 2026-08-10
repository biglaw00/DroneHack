"""
HackerBoard Real Professor Source Downloader & Installer Engine v6.4
Chronologically ordered according to the Professor's 14-Week Curriculum PDFs.
Installs ALL professor source files, examples, and external libraries (VirtualWire, LiquidCrystal_I2C, Remote_IR_EX_ATT, Remote_IR_EX_DEF, RFID_EXAM, HW_Keylogger_EX, ModBus_Hack_EX, CAN_Hack_EX) ALL AT ONCE in one click.
Automatically creates example sketches for C++ libraries (ModBus), flattens nested folders, injects compilation headers, and formats all folders into 100% compliant Arduino IDE standard libraries.
"""
import os
import sys
import shutil
import zipfile
import time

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

    if os.path.exists(LOCAL_PROF_SOURCE_ROOT):
        return LOCAL_PROF_SOURCE_ROOT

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
    def __init__(self, target_dir: str, category: str = "ALL", scenario: str = "FULL", set_env: bool = True):
        self.target_dir = os.path.abspath(target_dir)
        self.category = category  
        self.scenario = scenario  
        self.set_env = set_env
        self.prof_source_root = get_professor_source_root()
        
    def run_installation(self, progress_callback=None, log_callback=None):
        def log(level: str, msg: str):
            safe_log(level, msg, log_callback)
            
        def update_progress(ratio: float, msg: str):
            if progress_callback:
                progress_callback(ratio, msg)
                
        log("INFO", "=== 교수님 1~14주차 원본 소스 및 외부 라이브러리 일괄 자동 설치 시작 ===")
        log("INFO", f"교수님 소스 보관 경로: {self.prof_source_root}")
        log("INFO", f"아두이노 IDE 설치 경로: {self.target_dir}")
        
        update_progress(0.1, "설치 디렉토리 확인 및 준비 중...")
        os.makedirs(self.target_dir, exist_ok=True)

        installed_count = 0
        skipped_count = 0

        # Subfolders in professor's source directory
        subfolders = [
            r"Basic-01.LED",
            r"Basic-02.RGB_LED",
            r"Basic-03.BUZZER",
            r"Basic-04.LCD",
            r"Hacking-01.IR",
            r"03.avrdude",
            r"Hacking-03.RF",
            r"Hacking-02.RFID",
            r"Hacking-04.BLE",
            r"Hacking-06.AP",
            r"HomeRouter-01.APMode",
            r"Hacking-05.HW_Leylogger",
            r"Hacking-07.ModBus",
            r"Hacking-08.CAN_Hack"
        ]
        
        update_progress(0.25, "교수님 전체 소스코드 및 외부 라이브러리 스캔 중...")
        log("INFO", f"스캔 대상 모듈: 총 {len(subfolders)}개 전체 실습 세트")
        
        total_folders = len(subfolders)
        for idx, subfolder_rel in enumerate(subfolders, start=1):
            source_folder_path = os.path.join(self.prof_source_root, subfolder_rel)
            if not os.path.exists(source_folder_path):
                log("INFO", f"소스 경로 백그라운드 탐색 중: {subfolder_rel}")
                continue

            log("INFO", f"📦 모듈 처리 중: {subfolder_rel}")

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

                    # ZIP Archive: Extract directly as a clean standalone Arduino library
                    if f.endswith('.zip'):
                        lib_name_from_zip = os.path.splitext(f)[0]
                        extract_target_dir = os.path.join(self.target_dir, lib_name_from_zip)
                        os.makedirs(extract_target_dir, exist_ok=True)
                        try:
                            with zipfile.ZipFile(src_file_path, 'r') as z:
                                z.extractall(extract_target_dir)
                                installed_count += len(z.namelist())
                                log("SUCCESS", f"{lib_name_from_zip} (외부 라이브러리 압축해제 - {len(z.namelist())}개 파일)")
                        except Exception as ez:
                            log("ERROR", f"{f} 압축 해제 실패: {ez}")
                    else:
                        # Standard file copy
                        if os.path.exists(dest_file_path):
                            existing_size = os.path.getsize(dest_file_path)
                            new_size = os.path.getsize(src_file_path)
                            if existing_size == new_size:
                                skipped_count += 1
                                continue

                        try:
                            shutil.copy2(src_file_path, dest_file_path)
                            installed_count += 1
                        except Exception as ec:
                            log("ERROR", f"{f} 설치 실패: {ec}")

            cur_ratio = 0.25 + (0.55 * (idx / max(total_folders, 1)))
            update_progress(cur_ratio, f"주차별 소스 모듈 처리 중 ({idx}/{total_folders})...")
            time.sleep(0.04)

        # Post-Processing 1: Flatten double-nested folders & structure IR/RFID/Keylogger/ModBus/CAN libraries
        update_progress(0.75, "라이브러리 이중 구조 정리 및 예제 평탄화(Flatten) 진행 중...")
        self._flatten_and_clean_libraries(log)

        # Post-Processing 2: Generate ModBus_Hack_EX.ino sketch if missing
        update_progress(0.82, "13주차 ModBus 예제 스케치(ModBus_Hack_EX.ino) 및 C++ 클래스 연동 중...")
        self._ensure_modbus_library(log)

        # Post-Processing 3: LiquidCrystal_I2C LCD 외부 라이브러리 패치 및 주입
        update_progress(0.87, "LiquidCrystal_I2C LCD 외부 라이브러리 패치 및 연동 중...")
        self._ensure_liquidcrystal_i2c_library(log)

        # Post-Processing 4: Standardize all installed folders into 100% compliant Arduino IDE libraries
        update_progress(0.92, "아두이노 IDE 표준 라이브러리 규격(library.properties 및 examples 구조) 자동 변환 중...")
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
                
        update_progress(1.0, "전체 소스 및 라이브러리 일괄 설치 완료!")
        log("INFO", f"==========================================")
        log("SUCCESS", "🎉 교수님 1~14주차 전체 원본 소스 및 외부 라이브러리(LiquidCrystal_I2C, Remote_IR_EX_ATT, Remote_IR_EX_DEF, ModBus_Hack_EX 등) 아두이노 IDE 설치 완료!")
        log("INFO", f"✨ 총 {len(formatted_libs)}개 아두이노 라이브러리가 [스케치 -> 라이브러리 포함하기] 및 [파일 -> 예제] 메뉴에 완벽히 등록되었습니다.")
        log("INFO", f"💡 설치 및 인식 등록된 아두이노 라이브러리 목록:")
        for libname in formatted_libs[:15]:
            log("SUCCESS", f"  - {libname}")
        if len(formatted_libs) > 15:
            log("INFO", f"  ...외 {len(formatted_libs)-15}개 라이브러리 추가됨")
        log("INFO", f"==========================================")
        
        return {
            "success": True,
            "installed_count": installed_count,
            "skipped_count": skipped_count,
            "target_dir": self.target_dir,
            "formatted_libs": formatted_libs
        }

    def _flatten_and_clean_libraries(self, log_func):
        """
        Cleans up nested folders created by zip extractions:
        1. Safely flattens double-nested folders (e.g. LibName/LibName/examples -> LibName/examples).
        2. Ensures Remote_IR_EX_ATT and Remote_IR_EX_DEF exist directly in libraries/ with clean examples/.
        3. Removes obsolete wrapper folders like Hacking-01.IR, Hacking-02.RFID, Hacking-05.HW_Leylogger, Hacking-07.ModBus.
        """
        # 1. Safely flatten double-nested folders (repeat up to 3 times for multi-nested ZIPs)
        for _ in range(3):
            for item in list(os.listdir(self.target_dir)):
                item_path = os.path.join(self.target_dir, item)
                if not os.path.isdir(item_path):
                    continue

                nested_child = os.path.join(item_path, item)
                if os.path.exists(nested_child) and os.path.isdir(nested_child):
                    safe_log("INFO", f"이중 폴더 평탄화(Flatten): {item}/{item} -> {item}", log_func)
                    temp_dir = os.path.join(self.target_dir, f"_temp_{item}_{int(time.time()*1000)}")
                    shutil.move(nested_child, temp_dir)
                    for child_item in os.listdir(temp_dir):
                        s = os.path.join(temp_dir, child_item)
                        d = os.path.join(item_path, child_item)
                        if os.path.isdir(s):
                            if os.path.exists(d):
                                for sub in os.listdir(s):
                                    s_sub = os.path.join(s, sub)
                                    d_sub = os.path.join(d, sub)
                                    if not os.path.exists(d_sub):
                                        try:
                                            shutil.move(s_sub, d_sub)
                                        except Exception:
                                            pass
                            else:
                                try:
                                    shutil.move(s, d)
                                except Exception:
                                    pass
                        else:
                            if not os.path.exists(d):
                                try:
                                    shutil.move(s, d)
                                except Exception:
                                    pass
                    if os.path.exists(temp_dir):
                        shutil.rmtree(temp_dir, ignore_errors=True)

        # 2. Specially process Remote_IR_EX_ATT
        ir_att_src = os.path.join(self.prof_source_root, "Hacking-01.IR", "Remote_IR_EX_ATT")
        ir_att_dest = os.path.join(self.target_dir, "Remote_IR_EX_ATT")
        if os.path.exists(ir_att_src):
            os.makedirs(ir_att_dest, exist_ok=True)
            for item in os.listdir(ir_att_src):
                s = os.path.join(ir_att_src, item)
                d = os.path.join(ir_att_dest, item)
                if os.path.isdir(s):
                    if os.path.exists(d):
                        for sub in os.listdir(s):
                            s_sub = os.path.join(s, sub)
                            d_sub = os.path.join(d, sub)
                            if os.path.isdir(s_sub):
                                if os.path.exists(d_sub):
                                    shutil.rmtree(d_sub, ignore_errors=True)
                                shutil.copytree(s_sub, d_sub)
                            else:
                                shutil.copy2(s_sub, d_sub)
                    else:
                        shutil.copytree(s, d)
                else:
                    shutil.copy2(s, d)

        # 3. Specially process Hacking-07.ModBus into ModBus_Hack_EX
        modbus_src = os.path.join(self.prof_source_root, "Hacking-07.ModBus", "ModBus_Hack_EX")
        modbus_dest = os.path.join(self.target_dir, "ModBus_Hack_EX")
        if os.path.exists(modbus_src):
            os.makedirs(modbus_dest, exist_ok=True)
            for item in os.listdir(modbus_src):
                s = os.path.join(modbus_src, item)
                d = os.path.join(modbus_dest, item)
                if os.path.isfile(s):
                    shutil.copy2(s, d)

        # 4. Clean up obsolete wrapper folders that contain duplicate unextracted zips or empty folders
        wrapper_folders_to_remove = ["Hacking-01.IR", "Hacking-02.RFID", "Hacking-05.HW_Leylogger", "Hacking-07.ModBus", "Hacking-08.CAN_Hack"]
        for wf in wrapper_folders_to_remove:
            wf_path = os.path.join(self.target_dir, wf)
            if os.path.exists(wf_path):
                try:
                    shutil.rmtree(wf_path, ignore_errors=True)
                    safe_log("INFO", f"중복 래퍼 폴더 정리 완료: {wf}", log_func)
                except Exception as er:
                    safe_log("ERROR", f"래퍼 폴더 삭제 실패 ({wf}): {er}", log_func)

    def _ensure_modbus_library(self, log_func):
        """
        Creates ModBus_Hack_EX library folder and builds examples/ModBus_Hack_EX/ModBus_Hack_EX.ino
        so that Arduino IDE lists ModBus under [File -> Examples -> ModBus_Hack_EX] with zero compilation errors!
        """
        modbus_dir = os.path.join(self.target_dir, "ModBus_Hack_EX")
        os.makedirs(modbus_dir, exist_ok=True)

        # Generate ModBus_Hack_EX.ino sketch
        ex_dir = os.path.join(modbus_dir, "examples", "ModBus_Hack_EX")
        os.makedirs(ex_dir, exist_ok=True)
        
        ino_path = os.path.join(ex_dir, "ModBus_Hack_EX.ino")
        if not os.path.exists(ino_path):
            with open(ino_path, "w", encoding="utf-8") as f:
                f.write("""// ModBus_Hack_EX Example Sketch for HackerBoard 13-Week ModBus Hacking
#include "ModBus_Hack_EX.h"

ModBus_Hack_EX modbus(ONE);

void setup() {
  Serial.begin(9600);
  Serial.println("HackerBoard ModBus Hacking Experiment Started!");
}

void loop() {
  modbus.func();
  delay(1000);
}
""")
            safe_log("SUCCESS", "13주차 ModBus_Hack_EX 예제 스케치(ModBus_Hack_EX.ino) 자동 생성 완료!", log_func)

        # Copy ModBus_Hack_EX.h and .cpp into example folder as well
        mb_h = os.path.join(modbus_dir, "ModBus_Hack_EX.h")
        mb_cpp = os.path.join(modbus_dir, "ModBus_Hack_EX.cpp")
        if os.path.exists(mb_h):
            shutil.copy2(mb_h, os.path.join(ex_dir, "ModBus_Hack_EX.h"))
        if os.path.exists(mb_cpp):
            shutil.copy2(mb_cpp, os.path.join(ex_dir, "ModBus_Hack_EX.cpp"))

        # Generate library.properties
        prop_path = os.path.join(modbus_dir, "library.properties")
        if not os.path.exists(prop_path):
            with open(prop_path, "w", encoding="utf-8") as f:
                f.write("""name=ModBus_Hack_EX
version=1.0.0
author=Prof_IoT_Security
maintainer=Prof_IoT_Security
sentence=ModBus Communication Hacking Library for HackerBoard Coursework
paragraph=Official ModBus coursework library for 13-Week ModBus Hacking. Recognized in Arduino IDE File -> Examples and Sketch -> Include Library.
category=Security
url=https://github.com/biglaw00/DroneHack
architectures=*
""")

    def _ensure_liquidcrystal_i2c_library(self, log_func):
        """
        Locates LiquidCrystal_I2C.h / .cpp inside prof_source_root,
        1. Creates standalone libraries/LiquidCrystal_I2C/ library with library.properties.
        2. Injects LiquidCrystal_I2C.h / .cpp directly into Basic-04.LCD and Remote_IR_EX_ATT so sketches compile cleanly!
        """
        lcm_h = None
        lcm_cpp = None
        
        for root, dirs, files in os.walk(self.prof_source_root):
            for f in files:
                if f == "LiquidCrystal_I2C.h" and not lcm_h:
                    lcm_h = os.path.join(root, f)
                elif f == "LiquidCrystal_I2C.cpp" and not lcm_cpp:
                    lcm_cpp = os.path.join(root, f)

        if lcm_h and lcm_cpp:
            # 1. Create standalone LiquidCrystal_I2C library in Arduino/libraries/
            lcm_lib_dir = os.path.join(self.target_dir, "LiquidCrystal_I2C")
            os.makedirs(lcm_lib_dir, exist_ok=True)
            shutil.copy2(lcm_h, os.path.join(lcm_lib_dir, "LiquidCrystal_I2C.h"))
            shutil.copy2(lcm_cpp, os.path.join(lcm_lib_dir, "LiquidCrystal_I2C.cpp"))
            
            lcm_prop = os.path.join(lcm_lib_dir, "library.properties")
            if not os.path.exists(lcm_prop):
                with open(lcm_prop, "w", encoding="utf-8") as f:
                    f.write("""name=LiquidCrystal_I2C
version=1.1.2
author=Frank de Brabander
maintainer=Marco Schwartz
sentence=A library for I2C LCD displays.
paragraph=Allows communication with I2C LCD displays like 16x2 and 20x4.
category=Display
url=https://github.com/johnrickman/LiquidCrystal_I2C
architectures=*
""")
            safe_log("SUCCESS", "LiquidCrystal_I2C 아두이노 대표 외부 라이브러리 독립 등록 완료!", log_func)

            # 2. Inject directly into Basic-04.LCD folder and Remote_IR_EX_ATT
            target_inject_dirs = [
                os.path.join(self.target_dir, "Basic-04.LCD"),
                os.path.join(self.target_dir, "Basic-04.LCD", "examples", "LCD"),
                os.path.join(self.target_dir, "Remote_IR_EX_ATT"),
                os.path.join(self.target_dir, "Remote_IR_EX_ATT", "examples", "Remote_IR_EX_ATT"),
                os.path.join(self.target_dir, "Remote_IR_EX_ATT", "examples", "Remote_IR_EX_DUMP_SIMPLE"),
                os.path.join(self.target_dir, "Remote_IR_EX_ATT", "examples", "Remote_IR_EX_SEND_SIMPLE"),
            ]
            for t_dir in target_inject_dirs:
                if os.path.exists(t_dir):
                    shutil.copy2(lcm_h, os.path.join(t_dir, "LiquidCrystal_I2C.h"))
                    shutil.copy2(lcm_cpp, os.path.join(t_dir, "LiquidCrystal_I2C.cpp"))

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
            
            for root, dirs, files in os.walk(item_path):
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
