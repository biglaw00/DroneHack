"""
HackerBoard Arduino IDE Library Setup Wizard GUI App
Standard Windows 1-Click Setup Wizard UI built with CustomTkinter
Steps: Welcome -> Select Target Path -> Install Progress -> Finish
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

        self.title("해커보드 실전사물인터넷보안실무 라이브러리 일괄 설치 마법사 v5.0")
        self.geometry("860 x 620")
        self.minsize(800, 560)

        # Wizard State Variables: 1: Welcome, 2: Select Path, 3: Installing, 4: Finish
        self.current_step = 1  
        default_arduino_path = downloader_engine.detect_arduino_libraries_path()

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
            text="⚡ 해커보드 아두이노 라이브러리 일괄 설치 마법사",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color="#89B4FA"
        )
        self.header_title.pack(anchor="w", padx=24, pady=(16, 2))

        self.header_subtitle = ctk.CTkLabel(
            self.header_frame,
            text="교수님의 1~14주차 실전사물인터넷보안실무 원본 소스 및 외부 라이브러리(VirtualWire 포함) 일괄 연동",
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
            self._render_step2_path()
        elif step == 3:
            self._render_step3_installing()
        elif step == 4:
            self._render_step4_finish()

    # Step 1: Welcome Overview
    def _render_step1_welcome(self):
        self.header_title.configure(text="⚡ 해커보드 라이브러리 일괄 설치 마법사에 오신 것을 환영합니다")
        self.header_subtitle.configure(text="교수님의 1~14주차 실전사물인터넷보안실무 소스 및 외부 라이브러리를 일괄 자동 연동합니다.")

        self.btn_back.configure(state="disabled")
        self.btn_next.configure(state="normal", text="다음(N) >")
        self.btn_cancel.configure(state="normal", text="취소")

        frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=40, pady=30)

        welcome_lbl = ctk.CTkLabel(
            frame,
            text="이 마법사는 클릭 한 번으로 교수님의 1~14주차 전체 소스와 외부 라이브러리를 아두이노 IDE에 자동 배치해 줍니다.",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#CDD6F4"
        )
        welcome_lbl.pack(anchor="w", pady=(0, 16))

        features_box = ctk.CTkFrame(frame, corner_radius=10, fg_color="#181825")
        features_box.pack(fill="x", pady=10)

        feature_items = [
            "✅ 1주차~14주차 전체 실습 원본 소스코드 657개 파일 일괄 자동 연동",
            "📡 RF 외부 라이브러리(VirtualWire.zip) 및 RFID, HW Keylogger, CAN 버스 라이브러리 자동 해제",
            "💡 기초 실습 모듈 (Basic LED, RGB LED, Buzzer, LCD) 및 펌웨어 플래셔(avrdude) 포함",
            "📂 아두이노 IDE 경로(OneDrive/문서/Arduino/libraries) 자동 감지 배치",
            "🛠️ 아두이노 IDE 메뉴 [스케치 -> 라이브러리 포함하기] & [파일 -> 예제] 100% 자동 인식 변환"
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

    # Step 2: Select Target Folder
    def _render_step2_path(self):
        self.header_title.configure(text="📂 아두이노 IDE 라이브러리 설치 경로 확인")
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

    # Step 3: Installing Progress
    def _render_step3_installing(self):
        self.header_title.configure(text="⏳ 전체 소스 복사 및 외부 라이브러리 연동 진행 중")
        self.header_subtitle.configure(text="교수님의 소스코드를 복사하고 VirtualWire 등 외부 라이브러리를 자동 구성하고 있습니다.")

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
        set_env = self.auto_env_var.get()

        engine = downloader_engine.HackerBoardInstallerEngine(
            target_dir=target_dir,
            category="ALL",
            scenario="FULL",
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
            self._show_step(4)
        else:
            messagebox.showerror("설치 오류", f"설치 중 오류가 발생했습니다:\n{result}")
            self._show_step(2)

    # Step 4: Finish
    def _render_step4_finish(self):
        self.header_title.configure(text="🎉 해커보드 라이브러리 일괄 설치 완료!")
        self.header_subtitle.configure(text="교수님의 원본 소스와 VirtualWire 외부 라이브러리가 아두이노 IDE에 완벽 배치되었습니다.")

        self.btn_back.configure(state="disabled")
        self.btn_next.configure(state="normal", text="마침(F)")
        self.btn_cancel.configure(state="disabled")

        frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=40, pady=30)

        badge_box = ctk.CTkFrame(frame, corner_radius=10, fg_color="#181825")
        badge_box.pack(fill="x", pady=(0, 16))

        success_lbl = ctk.CTkLabel(
            badge_box,
            text="✅ 교수님 원본 소스 & 외부 라이브러리(VirtualWire 등) 연동 완료!",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color="#A6E3A1"
        )
        success_lbl.pack(anchor="w", padx=20, pady=(16, 6))

        if self.installed_result:
            summary_txt = (
                f"・ 설치 경로: {self.installed_result['target_dir']}\n"
                f"・ 신규 설치: {self.installed_result['installed_count']}개 파일\n"
                f"・ 중복 제외: {self.installed_result['skipped_count']}개 파일\n"
                f"・ 아두이노 IDE 등록 라이브러리: {len(self.installed_result.get('formatted_libs', []))}개 세트"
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
            text="💡 아두이노 IDE를 열면 [스케치 -> 라이브러리 포함하기] 및 [파일 -> 예제] 메뉴에서 즉시 소스를 사용하실 수 있습니다.",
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
        elif self.current_step == 4:
            if self.open_folder_var.get() and self.installed_result:
                target_p = self.installed_result.get('target_dir')
                if target_p and os.path.exists(target_p):
                    os.startfile(target_p)
            self.destroy()

    def _on_back_click(self):
        if self.current_step == 2:
            self._show_step(1)

def main():
    app = HackerBoardSetupWizardApp()
    app.mainloop()

if __name__ == "__main__":
    main()
