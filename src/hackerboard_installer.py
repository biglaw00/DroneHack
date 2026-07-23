"""
HackerBoard Arduino IDE Library Installer GUI App
Modern Dark Theme Desktop Application built with CustomTkinter
Auto-detects active Arduino IDE libraries path (including OneDrive/문서/Arduino/libraries)
Maps professor's real source code modules and coursework files directly to Arduino IDE.
"""
import os
import sys
import threading
import time
import tkinter as tk
from tkinter import filedialog, messagebox
import customtkinter as ctk

# Ensure current directory and src directory are in sys.path
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.insert(0, parent_dir)

try:
    import downloader_engine
except ImportError:
    from src import downloader_engine

# CustomTkinter Theme Setup
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class HackerBoardInstallerApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("HackerBoard Professor Source Installer v2.0 - Naviworks-LabCOR")
        self.geometry("980 x 800")
        self.minsize(920, 720)

        # State Variables
        default_arduino_path = downloader_engine.detect_arduino_libraries_path()
        
        self.selected_category = tk.StringVar(value="RF")
        self.selected_scenario = tk.StringVar(value="ATTACK")
        self.target_path_var = tk.StringVar(value=default_arduino_path)
        self.auto_env_var = tk.BooleanVar(value=True)
        self.is_installing = False

        self._build_ui()

    def _build_ui(self):
        # 1. Header Frame
        header_frame = ctk.CTkFrame(self, corner_radius=12, fg_color="#1E1E2E")
        header_frame.pack(fill="x", padx=16, pady=(16, 8))

        header_title = ctk.CTkLabel(
            header_frame,
            text="⚡ HACKERBOARD PROFESSOR SOURCE INSTALLER",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="#89B4FA"
        )
        header_title.pack(anchor="w", padx=20, pady=(12, 2))

        header_sub = ctk.CTkLabel(
            header_frame,
            text="교수님 실전사물인터넷보안실무 원본 소스코드 & 아두이노 라이브러리 자동 설치기",
            font=ctk.CTkFont(size=13),
            text_color="#A6ADC8"
        )
        header_sub.pack(anchor="w", padx=20, pady=(0, 12))

        self.status_badge = ctk.CTkLabel(
            header_frame,
            text=" 🟢 원본 소스 연동됨 ",
            font=ctk.CTkFont(size=12, weight="bold"),
            fg_color="#313244",
            text_color="#A6E3A1",
            corner_radius=8
        )
        self.status_badge.place(relx=0.96, rely=0.5, anchor="e")

        # 2. Main Content Frame (Tabs & Settings)
        content_frame = ctk.CTkFrame(self, corner_radius=12, fg_color="#181825")
        content_frame.pack(fill="both", expand=True, padx=16, pady=8)

        # Tabview for 9 Categories
        self.tabview = ctk.CTkTabview(content_frame, corner_radius=10, fg_color="#1E1E2E")
        self.tabview.pack(fill="x", padx=16, pady=12)

        tab_rf = self.tabview.add("📡 RF (무선)")
        tab_ir = self.tabview.add("🚨 IR (적외선)")
        tab_rfid = self.tabview.add("🔑 RFID")
        tab_ble = self.tabview.add("📶 BLE")
        tab_keylogger = self.tabview.add("⌨️ Keylogger")
        tab_can = self.tabview.add("🔌 ModBus/CAN")
        tab_ap = self.tabview.add("🌐 AP/Router")
        tab_basic = self.tabview.add("💡 Basic IoT")
        tab_integrated = self.tabview.add("📦 전체통합 (Naviworks)")

        # Populate Category Tabs
        self._create_scenario_selectors(tab_rf, "RF", "RF 주파수 송수신 (RF_TX, RF_RX, VirtualWire)")
        self._create_scenario_selectors(tab_ir, "IR", "적외선 센서 해킹 및 방어 (Remote_IR_EX_ATT/DEF)")
        self._create_scenario_selectors(tab_rfid, "RFID", "RFID/NFC 스마트키 태그 읽기/쓰기 스푸핑 (MFRC522)")
        self._create_scenario_selectors(tab_ble, "BLE", "블루투스 BLE 센서 데이터 탈취 및 패킷 교란")
        self._create_scenario_selectors(tab_keylogger, "KEYLOGGER", "USB 하드웨어 키로거 인젝션 및 디텍션")
        self._create_scenario_selectors(tab_can, "MODBUS_CAN", "산업용 ModBus & CAN 버스 차량/드론 제어 해킹")
        self._create_scenario_selectors(tab_ap, "AP_ROUTER", "와이파이 공유기 AP 모드 해킹 및 패킷 캡처")
        self._create_scenario_selectors(tab_basic, "BASIC_IOT", "기초 IoT 실습 (LED, RGB, Buzzer, LCD, avrdude)")
        self._create_scenario_selectors(tab_integrated, "NAVIWORKS_INTEGRATED", "교수님 원본 소스코드 전체 일괄 설치")

        # Handle tab change
        self.tabview._segmented_button.configure(command=self._on_tab_change)

        # 3. Path & Environment Settings Frame
        path_frame = ctk.CTkFrame(content_frame, corner_radius=10, fg_color="#1E1E2E")
        path_frame.pack(fill="x", padx=16, pady=(0, 12))

        path_label = ctk.CTkLabel(
            path_frame,
            text="📂 아두이노 IDE 라이브러리 설치 경로 (Arduino IDE Libraries Path):",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#CDD6F4"
        )
        path_label.pack(anchor="w", padx=16, pady=(10, 2))

        path_hint = ctk.CTkLabel(
            path_frame,
            text="💡 감지됨: 해당 경로에 교수님 원본 소스가 설치되며, 아두이노 IDE가 바로 인식합니다.",
            font=ctk.CTkFont(size=11),
            text_color="#A6E3A1"
        )
        path_hint.pack(anchor="w", padx=16, pady=(0, 4))

        path_entry_box = ctk.CTkFrame(path_frame, fg_color="transparent")
        path_entry_box.pack(fill="x", padx=16, pady=(0, 8))

        self.path_entry = ctk.CTkEntry(
            path_entry_box,
            textvariable=self.target_path_var,
            font=ctk.CTkFont(size=13),
            fg_color="#313244",
            border_color="#45475A"
        )
        self.path_entry.pack(side="left", fill="x", expand=True, padx=(0, 8))

        browse_btn = ctk.CTkButton(
            path_entry_box,
            text="📁 경로 변경...",
            width=110,
            command=self._browse_path,
            fg_color="#45475A",
            hover_color="#585B70"
        )
        browse_btn.pack(side="right")

        env_chk = ctk.CTkCheckBox(
            path_frame,
            text="⚙️ 윈도우 시스템/사용자 환경 변수(HACKERBOARD_HOME & PATH) 자동 등록",
            variable=self.auto_env_var,
            font=ctk.CTkFont(size=12),
            text_color="#BAC2DE",
            fg_color="#89B4FA",
            hover_color="#B4BEFE"
        )
        env_chk.pack(anchor="w", padx=16, pady=(0, 12))

        # 4. Action & Progress Section
        action_frame = ctk.CTkFrame(self, corner_radius=12, fg_color="#1E1E2E")
        action_frame.pack(fill="x", padx=16, pady=4)

        self.install_btn = ctk.CTkButton(
            action_frame,
            text="🚀 교수님 원본 소스 아두이노 IDE에 자동 설치 시작",
            font=ctk.CTkFont(size=16, weight="bold"),
            height=46,
            fg_color="#89B4FA",
            text_color="#11111B",
            hover_color="#B4BEFE",
            command=self._start_installation
        )
        self.install_btn.pack(fill="x", padx=16, pady=(12, 8))

        progress_box = ctk.CTkFrame(action_frame, fg_color="transparent")
        progress_box.pack(fill="x", padx=16, pady=(0, 12))

        self.progress_bar = ctk.CTkProgressBar(progress_box, height=12, corner_radius=6, progress_color="#A6E3A1")
        self.progress_bar.set(0.0)
        self.progress_bar.pack(side="left", fill="x", expand=True, padx=(0, 12))

        self.progress_label = ctk.CTkLabel(
            progress_box,
            text="0%",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#A6ADC8",
            width=45
        )
        self.progress_label.pack(side="right")

        # 5. Console Log Terminal
        console_frame = ctk.CTkFrame(self, corner_radius=12, fg_color="#11111B")
        console_frame.pack(fill="both", expand=True, padx=16, pady=(4, 16))

        console_title = ctk.CTkLabel(
            console_frame,
            text="💻 실시간 설치 및 중복 제외 로그 (Console Log Output)",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#89B4FA"
        )
        console_title.pack(anchor="w", padx=16, pady=(8, 4))

        self.log_textbox = ctk.CTkTextbox(
            console_frame,
            font=ctk.CTkFont(family="Consolas", size=12),
            fg_color="#1E1E2E",
            text_color="#CDD6F4",
            wrap="word",
            corner_radius=8
        )
        self.log_textbox.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        self._append_log("INFO", f"교수님 원본 소스 경로가 감지되었습니다: {downloader_engine.PROF_SOURCE_ROOT}")
        self._append_log("INFO", f"아두이노 IDE 목표 경로: {self.target_path_var.get()}")
        self._append_log("INFO", "카테고리 및 시나리오를 선택 후 설치 버튼을 누르세요.")

    def _create_scenario_selectors(self, parent_tab, category_key, description):
        container = ctk.CTkFrame(parent_tab, fg_color="transparent")
        container.pack(fill="x", padx=10, pady=10)

        desc_label = ctk.CTkLabel(
            container,
            text=f"📋 모듈 설명: {description}",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#BAC2DE"
        )
        desc_label.pack(anchor="w", pady=(0, 6))

        label = ctk.CTkLabel(
            container,
            text="⚙️ 시나리오 선택 (Scenario Suite Selection):",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#89B4FA"
        )
        label.pack(anchor="w", pady=(4, 8))

        rb_attack = ctk.CTkRadioButton(
            container,
            text=f"⚔️ 공격 시나리오 세트 ({category_key} Attack) - 공격용 원본 소스 및 공격 패키지",
            value="ATTACK",
            variable=self.selected_scenario,
            font=ctk.CTkFont(size=13),
            text_color="#F38BA8"
        )
        rb_attack.pack(anchor="w", pady=4, padx=8)

        rb_defense = ctk.CTkRadioButton(
            container,
            text=f"🛡️ 방어 시나리오 세트 ({category_key} Defense) - 방어용 원본 소스 및 라이브러리 검증 모듈",
            value="DEFENSE",
            variable=self.selected_scenario,
            font=ctk.CTkFont(size=13),
            text_color="#A6E3A1"
        )
        rb_defense.pack(anchor="w", pady=4, padx=8)

        rb_full = ctk.CTkRadioButton(
            container,
            text=f"📦 전체 통합 패키지 ({category_key} Full) - 해당 카테고리의 모든 원본 소스 모듈 일체",
            value="FULL",
            variable=self.selected_scenario,
            font=ctk.CTkFont(size=13),
            text_color="#FAB387"
        )
        rb_full.pack(anchor="w", pady=4, padx=8)

    def _on_tab_change(self, tab_name):
        if "RF" in tab_name:
            self.selected_category.set("RF")
        elif "IR" in tab_name:
            self.selected_category.set("IR")
        elif "RFID" in tab_name:
            self.selected_category.set("RFID")
        elif "BLE" in tab_name:
            self.selected_category.set("BLE")
        elif "Keylogger" in tab_name:
            self.selected_category.set("KEYLOGGER")
        elif "ModBus" in tab_name:
            self.selected_category.set("MODBUS_CAN")
        elif "AP" in tab_name:
            self.selected_category.set("AP_ROUTER")
        elif "Basic" in tab_name:
            self.selected_category.set("BASIC_IOT")
        else:
            self.selected_category.set("NAVIWORKS_INTEGRATED")

    def _browse_path(self):
        chosen = filedialog.askdirectory(initialdir=self.target_path_var.get())
        if chosen:
            self.target_path_var.set(chosen)

    def _append_log(self, level, message):
        timestamp = time.strftime("%H:%M:%S")
        prefix = f"[{timestamp}] [{level}] "
        full_line = f"{prefix}{message}\n"

        self.log_textbox.configure(state="normal")
        self.log_textbox.insert("end", full_line)
        self.log_textbox.see("end")
        self.log_textbox.configure(state="disabled")

    def _update_progress_ui(self, ratio, message):
        self.progress_bar.set(ratio)
        self.progress_label.configure(text=f"{int(ratio * 100)}%")
        self._append_log("PROGRESS", message)

    def _start_installation(self):
        if self.is_installing:
            return

        target_dir = self.target_path_var.get().strip()
        if not target_dir:
            messagebox.showwarning("경고", "설치 경로를 입력해주세요.")
            return

        self.is_installing = True
        self.install_btn.configure(state="disabled", text="⏳ 소스 설치 진행 중...")
        self.status_badge.configure(text=" ⚡ 소스 배치 중... ", text_color="#FAB387")
        self.progress_bar.set(0.0)
        self.progress_label.configure(text="0%")

        category = self.selected_category.get()
        scenario = self.selected_scenario.get()
        set_env = self.auto_env_var.get()

        threading.Thread(
            target=self._run_installer_thread,
            args=(target_dir, category, scenario, set_env),
            daemon=True
        ).start()

    def _run_installer_thread(self, target_dir, category, scenario, set_env):
        engine = downloader_engine.HackerBoardInstallerEngine(
            target_dir=target_dir,
            category=category,
            scenario=scenario,
            set_env=set_env
        )

        def progress_cb(ratio, msg):
            self.after(0, self._update_progress_ui, ratio, msg)

        def log_cb(level, msg):
            self.after(0, self._append_log, level, msg)

        try:
            res = engine.run_installation(progress_callback=progress_cb, log_callback=log_cb)
            self.after(0, self._on_install_complete, True, res)
        except Exception as e:
            self.after(0, self._on_install_complete, False, str(e))

    def _on_install_complete(self, success, result):
        self.is_installing = False
        self.install_btn.configure(state="normal", text="🚀 교수님 원본 소스 아두이노 IDE에 자동 설치 시작")

        if success:
            self.status_badge.configure(text=" ✅ 원본 소스 설치 완료 ", text_color="#A6E3A1")
            messagebox.showinfo(
                "설치 완료",
                f"교수님의 실전사물인터넷보안실무 원본 소스가 아두이노 IDE 경로에 성공적으로 배치되었습니다!\n\n"
                f"・ 설치 경로: {result['target_dir']}\n"
                f"・ 신규 설치: {result['installed_count']}개 파일\n"
                f"・ 중복 제외(Skip): {result['skipped_count']}개 파일\n\n"
                f"💡 아두이노 IDE를 열면 [스케치 -> 라이브러리 포함하기] 및 [파일 -> 예제] 메뉴에서 즉시 교수님 소스를 사용하실 수 있습니다."
            )
        else:
            self.status_badge.configure(text=" ❌ 오류 발생 ", text_color="#F38BA8")
            messagebox.showerror("설치 실패", f"설치 중 오류가 발생했습니다:\n{result}")

def main():
    app = HackerBoardInstallerApp()
    app.mainloop()

if __name__ == "__main__":
    main()
