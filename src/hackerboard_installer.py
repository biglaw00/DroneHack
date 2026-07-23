"""
HackerBoard Arduino IDE Library Installer GUI App
Modern Dark Theme Desktop Application built with CustomTkinter
Chronologically ordered according to the Professor's 14-Week Curriculum PDFs.
Supports independent Attack / Defense / Full Scenario installation interfaces for each week.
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

        self.title("HackerBoard Professor Source Installer v3.0 - 14주차 공격/방어 개별 설치기")
        self.geometry("980 x 820")
        self.minsize(920, 740)

        # State Variables
        default_arduino_path = downloader_engine.detect_arduino_libraries_path()
        
        self.selected_category = tk.StringVar(value="BASIC_IOT")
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
            text="⚡ HACKERBOARD 14주차 공격/방어 원본 소스 설치기",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="#89B4FA"
        )
        header_title.pack(anchor="w", padx=20, pady=(12, 2))

        header_sub = ctk.CTkLabel(
            header_frame,
            text="교수님의 1~14주차 주차별 실무 소스코드 (기초 LED/Buzzer/LCD 및 IR, RF, RFID, BLE, 키로거, ModBus/CAN 공격/방어 개별 설치)",
            font=ctk.CTkFont(size=13),
            text_color="#A6ADC8"
        )
        header_sub.pack(anchor="w", padx=20, pady=(0, 12))

        self.status_badge = ctk.CTkLabel(
            header_frame,
            text=" 🟢 14주차 공격/방어 지원 ",
            font=ctk.CTkFont(size=12, weight="bold"),
            fg_color="#313244",
            text_color="#A6E3A1",
            corner_radius=8
        )
        self.status_badge.place(relx=0.96, rely=0.5, anchor="e")

        # 2. Main Content Frame (Tabs & Settings)
        content_frame = ctk.CTkFrame(self, corner_radius=12, fg_color="#181825")
        content_frame.pack(fill="both", expand=True, padx=16, pady=8)

        # Tabview for 10 Chronological Categories
        self.tabview = ctk.CTkTabview(content_frame, corner_radius=10, fg_color="#1E1E2E")
        self.tabview.pack(fill="x", padx=16, pady=12)

        tab_basic = self.tabview.add("💡 1~2주차 (Basic)")
        tab_ir = self.tabview.add("🚨 5주차 (IR)")
        tab_uart = self.tabview.add("🔌 6주차 (UART)")
        tab_rf = self.tabview.add("📡 7주차 (RF)")
        tab_rfid = self.tabview.add("🔑 8주차 (RFID)")
        tab_ble = self.tabview.add("📶 10주차 (BLE)")
        tab_ap = self.tabview.add("🌐 11주차 (AP/Router)")
        tab_keylogger = self.tabview.add("⌨️ 12주차 (Keylogger)")
        tab_can = self.tabview.add("🚗 13~14주차 (CAN/ModBus)")
        tab_integrated = self.tabview.add("📦 전체통합 (Naviworks)")

        # Populate Category Tabs with Descriptions
        self._create_scenario_selectors(tab_basic, "BASIC_IOT", "1~2주차: 사물인터넷 개요 & 기초 실습 (LED_SENSOR, STOP_LIGHT_LED, RGB_LED, BUZZER, LCD 소스 포함)")
        self._create_scenario_selectors(tab_ir, "IR", "5주차: 적외선(IR) 해킹 및 보안 (Remote_IR_EX_ATT 공격 vs Remote_IR_EX_DEF 방어)")
        self._create_scenario_selectors(tab_uart, "UART", "6주차: UART 시리얼 해킹 (03.avrdude 펌웨어 인젝션 공격 vs Serial_LED_control 방어)")
        self._create_scenario_selectors(tab_rf, "RF", "7주차: RF 무선주파수 해킹 (RF_TX 스푸핑 공격 vs RF_RX/VirtualWire 수신 방어)")
        self._create_scenario_selectors(tab_rfid, "RFID", "8주차: RFID/NFC 스마트키 해킹 (RFID_WRITE_ATT 태그 위조 vs RFID_READ_DEF/MFRC522 검증)")
        self._create_scenario_selectors(tab_ble, "BLE", "10주차: BLE 블루투스 해킹 (BLE_SENSOR_AT 탈취 공격 vs BLE_SENSOR_receive 수신 방어)")
        self._create_scenario_selectors(tab_ap, "AP_ROUTER", "11주차: Home Router AP 공유기 해킹 (Home_Router 공격 vs APMode 방어)")
        self._create_scenario_selectors(tab_keylogger, "KEYLOGGER", "12주차: 하드웨어 USB Keylogger (HW_Keylogger_ATT 인젝션 vs HW_Keylogger_DEF 필터링)")
        self._create_scenario_selectors(tab_can, "MODBUS_CAN", "13~14주차: ModBus & CAN 버스 차량/드론 해킹 (ModBus_Hack_EX 공격 vs CAN_Hack_EX 방어)")
        self._create_scenario_selectors(tab_integrated, "NAVIWORKS_INTEGRATED", "교수님 1~14주차 전체 원본 소스코드 일괄 아두이노 IDE 연동")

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
            text="💡 자동 감지됨: 선택한 시나리오(공격/방어) 소스만 해당 경로에 깔끔하게 설치됩니다.",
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
            text="🚀 선택한 시나리오(공격/방어) 교수님 소스 아두이노 IDE에 자동 설치",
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

        self._append_log("INFO", "공격(Attack)과 방어(Defense)를 선택하여 독립 설치할 수 있는 인터페이스가 준비되었습니다.")
        self._append_log("INFO", f"아두이노 IDE 목표 경로: {self.target_path_var.get()}")
        self._append_log("INFO", "주차별 카테고리 및 시나리오(공격/방어)를 선택 후 설치 버튼을 누르세요.")

    def _create_scenario_selectors(self, parent_tab, category_key, description):
        container = ctk.CTkFrame(parent_tab, fg_color="transparent")
        container.pack(fill="x", padx=10, pady=10)

        desc_label = ctk.CTkLabel(
            container,
            text=f"📋 커리큘럼 과정: {description}",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#BAC2DE"
        )
        desc_label.pack(anchor="w", pady=(0, 6))

        label = ctk.CTkLabel(
            container,
            text="⚙️ 시나리오 선택 (Scenario Selection - 공격 / 방어 개별 선택):",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#89B4FA"
        )
        label.pack(anchor="w", pady=(4, 8))

        rb_attack = ctk.CTkRadioButton(
            container,
            text=f"⚔️ 공격 시나리오 전용 ({category_key} Attack Only) - 해당 주차의 공격용 원본 소스만 설치",
            value="ATTACK",
            variable=self.selected_scenario,
            font=ctk.CTkFont(size=13),
            text_color="#F38BA8"
        )
        rb_attack.pack(anchor="w", pady=4, padx=8)

        rb_defense = ctk.CTkRadioButton(
            container,
            text=f"🛡️ 방어 시나리오 전용 ({category_key} Defense Only) - 해당 주차의 방어용 원본 소스 및 검증 라이브러리만 설치",
            value="DEFENSE",
            variable=self.selected_scenario,
            font=ctk.CTkFont(size=13),
            text_color="#A6E3A1"
        )
        rb_defense.pack(anchor="w", pady=4, padx=8)

        rb_full = ctk.CTkRadioButton(
            container,
            text=f"📦 전체 통합 패키지 ({category_key} Full Suite) - 해당 주차의 공격 및 방어 원본 소스 전체 설치",
            value="FULL",
            variable=self.selected_scenario,
            font=ctk.CTkFont(size=13),
            text_color="#FAB387"
        )
        rb_full.pack(anchor="w", pady=4, padx=8)

    def _on_tab_change(self, tab_name):
        if "Basic" in tab_name:
            self.selected_category.set("BASIC_IOT")
        elif "IR" in tab_name:
            self.selected_category.set("IR")
        elif "UART" in tab_name:
            self.selected_category.set("UART")
        elif "RF" in tab_name:
            self.selected_category.set("RF")
        elif "RFID" in tab_name:
            self.selected_category.set("RFID")
        elif "BLE" in tab_name:
            self.selected_category.set("BLE")
        elif "AP" in tab_name:
            self.selected_category.set("AP_ROUTER")
        elif "Keylogger" in tab_name:
            self.selected_category.set("KEYLOGGER")
        elif "CAN" in tab_name:
            self.selected_category.set("MODBUS_CAN")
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
        self.install_btn.configure(state="disabled", text="⏳ 선택한 시나리오 소스 설치 진행 중...")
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
        self.install_btn.configure(state="normal", text="🚀 선택한 시나리오(공격/방어) 교수님 소스 아두이노 IDE에 자동 설치")

        scenario_name = "공격(Attack)" if self.selected_scenario.get() == "ATTACK" else ("방어(Defense)" if self.selected_scenario.get() == "DEFENSE" else "전체(Full)")

        if success:
            self.status_badge.configure(text=" ✅ 원본 소스 설치 완료 ", text_color="#A6E3A1")
            messagebox.showinfo(
                "설치 완료",
                f"교수님의 [{scenario_name}] 소스가 아두이노 IDE 경로에 성공적으로 배치되었습니다!\n\n"
                f"・ 설치 경로: {result['target_dir']}\n"
                f"・ 신규 설치: {result['installed_count']}개 파일\n"
                f"・ 중복/시나리오 제외(Skip): {result['skipped_count']}개 파일\n\n"
                f"💡 아두이노 IDE를 열면 [스케치 -> 라이브러리 포함하기] 및 [파일 -> 예제] 메뉴에서 해당 [{scenario_name}] 소스를 즉시 사용하실 수 있습니다."
            )
        else:
            self.status_badge.configure(text=" ❌ 오류 발생 ", text_color="#F38BA8")
            messagebox.showerror("설치 실패", f"설치 중 오류가 발생했습니다:\n{result}")

def main():
    app = HackerBoardInstallerApp()
    app.mainloop()

if __name__ == "__main__":
    main()
