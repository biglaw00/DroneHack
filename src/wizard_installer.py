"""
HackerBoard Arduino IDE Library Wizard Installer GUI App
Standard Windows Step-by-Step Setup Wizard UI built with CustomTkinter
Steps: Welcome -> Select Curriculum/Scenario -> Select Target Path -> Install Progress -> Finish
"""
import os
import sys
import threading
import time
import subprocess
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

class HackerBoardSetupWizardApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("해커보드 실전사물인터넷보안실무 라이브러리 설치 마법사 v4.0")
        self.geometry("860 x 640")
        self.minsize(800, 580)

        # Wizard State Variables
        self.current_step = 1  # 1: Welcome, 2: Select Module/Scenario, 3: Select Path, 4: Installing, 5: Finish
        default_arduino_path = downloader_engine.detect_arduino_libraries_path()

        self.category_var = tk.StringVar(value="BASIC_IOT")
        self.scenario_var = tk.StringVar(value="ATTACK")
        self.target_path_var = tk.StringVar(value=default_arduino_path)
        self.auto_env_var = tk.BooleanVar(value=True)
        self.open_folder_var = tk.BooleanVar(value=True)

        self.installed_result = None

        self._build_main_layout()
        self._show_step(1)

    def _build_main_layout(self):
        # Top Header Banner
        self.header_frame = ctk.CTkFrame(self, height=80, corner_radius=0, fg_color="#181825")
        self.header_frame.pack(fill="x", side="top")

        self.header_title = ctk.CTkLabel(
            self.header_frame,
            text="⚡ 해커보드 아두이노 라이브러리 설치 마법사",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color="#89B4FA"
        )
        self.header_title.pack(anchor="w", padx=24, pady=(16, 2))

        self.header_subtitle = ctk.CTkLabel(
            self.header_frame,
            text="교수님 1~14주차 실전사물인터넷보안실무 원본 소스 및 예제 자동 배치",
            font=ctk.CTkFont(size=12),
            text_color="#A6ADC8"
        )
        self.header_subtitle.pack(anchor="w", padx=24, pady=(0, 16))

        # Bottom Navigation Button Frame
        self.nav_frame = ctk.CTkFrame(self, height=60, corner_radius=0, fg_color="#181825")
        self.nav_frame.pack(fill="x", side="bottom")

        self.btn_cancel = ctk.CTkButton(
            self.nav_frame,
            text="취소",
            width=100,
            fg_color="#45475A",
            hover_color="#585B70",
            command=self.destroy
        )
        self.btn_cancel.pack(side="left", padx=20, pady=14)

        self.btn_next = ctk.CTkButton(
            self.nav_frame,
            text="다음(N) >",
            width=120,
            fg_color="#89B4FA",
            text_color="#11111B",
            hover_color="#B4BEFE",
            command=self._on_next_click
        )
        self.btn_next.pack(side="right", padx=20, pady=14)

        self.btn_back = ctk.CTkButton(
            self.nav_frame,
            text="< 이전(B)",
            width=100,
            fg_color="#313244",
            hover_color="#45475A",
            command=self._on_back_click
        )
        self.btn_back.pack(side="right", padx=(0, 10), pady=14)

        # Center Content Container Frame
        self.content_container = ctk.CTkFrame(self, corner_radius=0, fg_color="#1E1E2E")
        self.content_container.pack(fill="both", expand=True)

    def _clear_content_container(self):
        for child in self.content_container.winfo_children():
            child.destroy()

    def _show_step(self, step):
        self.current_step = step
        self._clear_content_container()

        if step == 1:
            self._render_step1_welcome()
        elif step == 2:
            self._render_step2_curriculum()
        elif step == 3:
            self._render_step3_path()
        elif step == 4:
            self._render_step4_installing()
        elif step == 5:
            self._render_step5_finish()

    # Step 1: Welcome
    def _render_step1_welcome(self):
        self.header_title.configure(text="⚡ 해커보드 라이브러리 설치 마법사에 오신 것을 환영합니다")
        self.header_subtitle.configure(text="교수님의 1~14주차 실전사물인터넷보안실무 수업 소스를 아두이노 IDE에 자동 설치합니다.")

        self.btn_back.configure(state="disabled")
        self.btn_next.configure(state="normal", text="다음(N) >")
        self.btn_cancel.configure(state="normal", text="취소")

        frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=40, pady=30)

        welcome_lbl = ctk.CTkLabel(
            frame,
            text="이 마법사는 교수님의 원본 소스코드와 라이브러리를 아두이노 IDE에 자동으로 연결해 줍니다.",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#CDD6F4"
        )
        welcome_lbl.pack(anchor="w", pady=(0, 16))

        features_box = ctk.CTkFrame(frame, corner_radius=10, fg_color="#181825")
        features_box.pack(fill="x", pady=10)

        feature_items = [
            "✅ 1주차~14주차 전체 교육과정 원본 소스 657개 파일 지원",
            "⚔️/🛡️ 주차별 공격(Attack) 및 방어(Defense) 시나리오 선택 설치 기능",
            "📂 아두이노 IDE 경로(OneDrive/문서/Arduino/libraries) 자동 설치 감지",
            "🛠️ 아두이노 IDE 예제 메뉴 [파일 -> 예제] 자동 인식 규격 변환",
            "🛡️ 기존 동일 파일 중복 보존 및 덮어쓰기 선택 지원"
        ]

        for item in feature_items:
            lbl = ctk.CTkLabel(
                features_box,
                text=item,
                font=ctk.CTkFont(size=13),
                text_color="#A6E3A1"
            )
            lbl.pack(anchor="w", padx=20, pady=6)

        info_lbl = ctk.CTkLabel(
            frame,
            text="계속하시려면 [다음] 버튼을 클릭하십시오.",
            font=ctk.CTkFont(size=12),
            text_color="#BAC2DE"
        )
        info_lbl.pack(anchor="w", pady=(20, 0))

    # Step 2: Select Curriculum Category & Scenario
    def _render_step2_curriculum(self):
        self.header_title.configure(text="⚙️ 교육과정 주차 및 시나리오(공격/방어) 선택")
        self.header_subtitle.configure(text="설치하고자 하는 수업 주차와 공격/방어 시나리오를 선택하십시오.")

        self.btn_back.configure(state="normal")
        self.btn_next.configure(state="normal", text="다음(N) >")
        self.btn_cancel.configure(state="normal")

        frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=40, pady=20)

        # Curriculum Category Select
        cat_lbl = ctk.CTkLabel(
            frame,
            text="1️⃣ 주차별 교육과정 모듈 선택:",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#89B4FA"
        )
        cat_lbl.pack(anchor="w", pady=(0, 6))

        categories = [
            ("💡 1~2주차: Basic IoT (기초 LED/RGB/Buzzer/LCD)", "BASIC_IOT"),
            ("🚨 5주차: IR 적외선 해킹 (Remote_IR_EX)", "IR"),
            ("🔌 6주차: UART 시리얼 해킹 (avrdude/Serial)", "UART"),
            ("📡 7주차: RF 무선주파수 해킹 (RF_TX/RX/VirtualWire)", "RF"),
            ("🔑 8주차: RFID/NFC 스마트키 해킹 (MFRC522)", "RFID"),
            ("📶 10주차: BLE 블루투스 해킹 (BLE_SENSOR)", "BLE"),
            ("🌐 11주차: Home Router AP 공유기 해킹", "AP_ROUTER"),
            ("⌨️ 12주차: HW Keylogger 하드웨어 키로거 해킹", "KEYLOGGER"),
            ("🚗 13~14주차: ModBus & CAN 버스 차량/드론 해킹", "MODBUS_CAN"),
            ("📦 전체통합: Naviworks-LabCOR (1~14주차 소스 전체)", "NAVIWORKS_INTEGRATED"),
        ]

        cat_names = [c[0] for c in categories]
        self.cat_map = {c[0]: c[1] for c in categories}
        self.reverse_cat_map = {c[1]: c[0] for c in categories}

        current_name = self.reverse_cat_map.get(self.category_var.get(), cat_names[0])

        self.cat_combo = ctk.CTkOptionMenu(
            frame,
            values=cat_names,
            font=ctk.CTkFont(size=13),
            fg_color="#313244",
            button_color="#45475A",
            dropdown_fg_color="#1E1E2E",
            command=self._on_combo_select
        )
        self.cat_combo.set(current_name)
        self.cat_combo.pack(fill="x", pady=(0, 16))

        # Scenario Select
        scen_lbl = ctk.CTkLabel(
            frame,
            text="2️⃣ 시나리오 선택 (공격 / 방어 개별 선택):",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#89B4FA"
        )
        scen_lbl.pack(anchor="w", pady=(8, 6))

        scen_box = ctk.CTkFrame(frame, corner_radius=10, fg_color="#181825")
        scen_box.pack(fill="x", pady=4)

        rb_att = ctk.CTkRadioButton(
            scen_box,
            text="⚔️ 공격 시나리오 전용 (Attack Only) - 해당 주차의 공격용 원본 소스만 독립 설치",
            value="ATTACK",
            variable=self.scenario_var,
            font=ctk.CTkFont(size=13),
            text_color="#F38BA8"
        )
        rb_att.pack(anchor="w", padx=16, pady=10)

        rb_def = ctk.CTkRadioButton(
            scen_box,
            text="🛡️ 방어 시나리오 전용 (Defense Only) - 해당 주차의 방어용 원본 소스 및 검증 라이브러리만 독립 설치",
            value="DEFENSE",
            variable=self.scenario_var,
            font=ctk.CTkFont(size=13),
            text_color="#A6E3A1"
        )
        rb_def.pack(anchor="w", padx=16, pady=10)

        rb_full = ctk.CTkRadioButton(
            scen_box,
            text="📦 전체 통합 패키지 (Full Suite) - 해당 주차의 공격 및 방어 소스 전체 설치",
            value="FULL",
            variable=self.scenario_var,
            font=ctk.CTkFont(size=13),
            text_color="#FAB387"
        )
        rb_full.pack(anchor="w", padx=16, pady=10)

    def _on_combo_select(self, choice):
        if choice in self.cat_map:
            self.category_var.set(self.cat_map[choice])

    # Step 3: Select Target Folder
    def _render_step3_path(self):
        self.header_title.configure(text="📂 아두이노 IDE 라이브러리 설치 경로 선택")
        self.header_subtitle.configure(text="교수님의 소스가 배치될 아두이노 IDE 라이브러리 폴더를 지정하십시오.")

        self.btn_back.configure(state="normal")
        self.btn_next.configure(state="normal", text="설치(I) >")
        self.btn_cancel.configure(state="normal")

        frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=40, pady=30)

        lbl = ctk.CTkLabel(
            frame,
            text="아두이노 IDE 라이브러리 설치 경로 (Arduino IDE Libraries Path):",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#CDD6F4"
        )
        lbl.pack(anchor="w", pady=(0, 6))

        path_box = ctk.CTkFrame(frame, fg_color="transparent")
        path_box.pack(fill="x", pady=6)

        entry = ctk.CTkEntry(
            path_box,
            textvariable=self.target_path_var,
            font=ctk.CTkFont(size=13),
            fg_color="#313244",
            border_color="#45475A"
        )
        entry.pack(side="left", fill="x", expand=True, padx=(0, 8))

        btn_browse = ctk.CTkButton(
            path_box,
            text="찾아보기...",
            width=110,
            fg_color="#45475A",
            hover_color="#585B70",
            command=self._browse_folder
        )
        btn_browse.pack(side="right")

        hint_lbl = ctk.CTkLabel(
            frame,
            text="💡 자동 감지됨: 사용자의 OneDrive/문서/Arduino/libraries 경로가 기본 선택됩니다.",
            font=ctk.CTkFont(size=11),
            text_color="#A6E3A1"
        )
        hint_lbl.pack(anchor="w", pady=(4, 16))

        chk_env = ctk.CTkCheckBox(
            frame,
            text="⚙️ 윈도우 시스템/사용자 환경 변수(HACKERBOARD_HOME & PATH) 자동 등록",
            variable=self.auto_env_var,
            font=ctk.CTkFont(size=12),
            text_color="#BAC2DE"
        )
        chk_env.pack(anchor="w", pady=6)

    def _browse_folder(self):
        chosen = filedialog.askdirectory(initialdir=self.target_path_var.get())
        if chosen:
            self.target_path_var.set(chosen)

    # Step 4: Installing
    def _render_step4_installing(self):
        self.header_title.configure(text="⏳ 소스 배치 및 아두이노 IDE 예제 변환 진행 중")
        self.header_subtitle.configure(text="선택한 소스코드를 복사하고 아두이노 IDE 인식 규격으로 자동 변환하고 있습니다.")

        self.btn_back.configure(state="disabled")
        self.btn_next.configure(state="disabled", text="설치 중...")
        self.btn_cancel.configure(state="disabled")

        frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=40, pady=20)

        self.lbl_status = ctk.CTkLabel(
            frame,
            text="설치를 준비하고 있습니다...",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#89B4FA"
        )
        self.lbl_status.pack(anchor="w", pady=(0, 8))

        self.progress_bar = ctk.CTkProgressBar(frame, height=14, corner_radius=7, progress_color="#A6E3A1")
        self.progress_bar.set(0.0)
        self.progress_bar.pack(fill="x", pady=(0, 12))

        # Realtime Log Box
        self.log_text = ctk.CTkTextbox(
            frame,
            font=ctk.CTkFont(family="Consolas", size=11),
            fg_color="#181825",
            text_color="#CDD6F4",
            wrap="word"
        )
        self.log_text.pack(fill="both", expand=True, pady=6)

        # Start Installation Thread
        threading.Thread(target=self._run_install_thread, daemon=True).start()

    def _run_install_thread(self):
        target_dir = self.target_path_var.get().strip()
        category = self.category_var.get()
        scenario = self.scenario_var.get()
        set_env = self.auto_env_var.get()

        engine = downloader_engine.HackerBoardInstallerEngine(
            target_dir=target_dir,
            category=category,
            scenario=scenario,
            set_env=set_env
        )

        def progress_cb(ratio, msg):
            self.after(0, self._update_install_progress, ratio, msg)

        def log_cb(level, msg):
            self.after(0, self._append_wizard_log, level, msg)

        try:
            res = engine.run_installation(progress_callback=progress_cb, log_callback=log_cb)
            self.after(0, self._on_wizard_complete, True, res)
        except Exception as e:
            self.after(0, self._on_wizard_complete, False, str(e))

    def _update_install_progress(self, ratio, msg):
        self.progress_bar.set(ratio)
        self.lbl_status.configure(text=msg)

    def _append_wizard_log(self, level, msg):
        timestamp = time.strftime("%H:%M:%S")
        self.log_text.configure(state="normal")
        self.log_text.insert("end", f"[{timestamp}] [{level}] {msg}\n")
        self.log_text.see("end")
        self.log_text.configure(state="disabled")

    def _on_wizard_complete(self, success, result):
        if success:
            self.installed_result = result
            self._show_step(5)
        else:
            messagebox.showerror("설치 오류", f"설치 중 오류가 발생했습니다:\n{result}")
            self._show_step(3)

    # Step 5: Finish
    def _render_step5_finish(self):
        self.header_title.configure(text="🎉 해커보드 설치 마법사 완료!")
        self.header_subtitle.configure(text="교수님의 소스코드가 아두이노 IDE 경로에 성공적으로 배치되었습니다.")

        self.btn_back.configure(state="disabled")
        self.btn_next.configure(state="normal", text="마침(F)")
        self.btn_cancel.configure(state="disabled")

        frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=40, pady=30)

        badge_box = ctk.CTkFrame(frame, corner_radius=10, fg_color="#181825")
        badge_box.pack(fill="x", pady=(0, 16))

        success_lbl = ctk.CTkLabel(
            badge_box,
            text="✅ 교수님 원본 소스 & 아두이노 IDE 예제 연동 완료!",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color="#A6E3A1"
        )
        success_lbl.pack(anchor="w", padx=20, pady=(16, 6))

        if self.installed_result:
            summary_txt = (
                f"・ 설치 경로: {self.installed_result['target_dir']}\n"
                f"・ 신규 설치: {self.installed_result['installed_count']}개 파일\n"
                f"・ 중복/시나리오 제외: {self.installed_result['skipped_count']}개 파일\n"
                f"・ 변환 등록된 아두이노 라이브러리: {len(self.installed_result.get('formatted_libs', []))}개"
            )
        else:
            summary_txt = "설치가 정상 완료되었습니다."

        sum_lbl = ctk.CTkLabel(
            badge_box,
            text=summary_txt,
            font=ctk.CTkFont(size=13),
            text_color="#CDD6F4",
            justify="left"
        )
        sum_lbl.pack(anchor="w", padx=20, pady=(0, 16))

        guide_lbl = ctk.CTkLabel(
            frame,
            text="💡 아두이노 IDE를 열면 [스케치 -> 라이브러리 포함하기] 및 [파일 -> 예제] 메뉴에서 소스를 바로 선택하실 수 있습니다.",
            font=ctk.CTkFont(size=12, weight="bold"),
            text_color="#89B4FA"
        )
        guide_lbl.pack(anchor="w", pady=10)

        chk_open = ctk.CTkCheckBox(
            frame,
            text="📂 완료 후 아두이노 IDE 라이브러리 설치 폴더 열기",
            variable=self.open_folder_var,
            font=ctk.CTkFont(size=12),
            text_color="#BAC2DE"
        )
        chk_open.pack(anchor="w", pady=10)

    # Navigation Click Handlers
    def _on_next_click(self):
        if self.current_step == 1:
            self._show_step(2)
        elif self.current_step == 2:
            self._show_step(3)
        elif self.current_step == 3:
            self._show_step(4)
        elif self.current_step == 5:
            if self.open_folder_var.get() and self.installed_result:
                target_p = self.installed_result.get('target_dir')
                if target_p and os.path.exists(target_p):
                    os.startfile(target_p)
            self.destroy()

    def _on_back_click(self):
        if self.current_step == 2:
            self._show_step(1)
        elif self.current_step == 3:
            self._show_step(2)

def main():
    app = HackerBoardSetupWizardApp()
    app.mainloop()

if __name__ == "__main__":
    main()
