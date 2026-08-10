"""
HackerBoard Arduino IDE Library Setup Wizard GUI App v6.0
Ultra-Intuitive Modern Dark Theme Setup Wizard for 1-Click Integrated Installation
Auto-detects active Arduino IDE libraries path and formats all libraries into 100% compliant Arduino IDE standard libraries.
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

        self.title("해커보드 1~14주차 원본 소스 원클릭 통합 설치기")
        self.geometry("900 x 660")
        self.minsize(840, 600)

        # Wizard State Variables
        self.current_step = 1  # 1: Overview & Path, 2: Installing, 3: Finish
        default_arduino_path = downloader_engine.detect_arduino_libraries_path()

        self.target_path_var = tk.StringVar(value=default_arduino_path)
        self.auto_env_var = tk.BooleanVar(value=True)
        self.open_folder_var = tk.BooleanVar(value=True)

        self.installed_result = None

        self._build_main_layout()
        self._show_step(1)

    def _build_main_layout(self):
        # Top Header Banner
        self.header_frame = ctk.CTkFrame(self, height=86, corner_radius=0, fg_color="#11131F")
        self.header_frame.pack(fill="x", side="top")

        self.header_title = ctk.CTkLabel(
            self.header_frame,
            text="⚡ HACKERBOARD 1~14주차 원클릭 통합 설치기",
            font=ctk.CTkFont(size=21, weight="bold"),
            text_color="#89B4FA"
        )
        self.header_title.pack(anchor="w", padx=26, pady=(16, 2))

        self.header_subtitle = ctk.CTkLabel(
            self.header_frame,
            text="교수님 실전사물인터넷보안실무 원본 소스 & 외부 라이브러리(VirtualWire 등) 아두이노 IDE 일괄 연동",
            font=ctk.CTkFont(size=12),
            text_color="#A6ADC8"
        )
        self.header_subtitle.pack(anchor="w", padx=26, pady=(0, 16))

        self.status_badge = ctk.CTkLabel(
            self.header_frame,
            text=" 🟢 통합 설치 준비 완료 ",
            font=ctk.CTkFont(size=12, weight="bold"),
            fg_color="#1E1E2E",
            text_color="#A6E3A1",
            corner_radius=8
        )
        self.status_badge.place(relx=0.96, rely=0.5, anchor="e")

        # Bottom Navigation Button Frame
        self.nav_frame = ctk.CTkFrame(self, height=64, corner_radius=0, fg_color="#11131F")
        self.nav_frame.pack(fill="x", side="bottom")

        self.btn_cancel = ctk.CTkButton(
            self.nav_frame,
            text="종료",
            width=100,
            fg_color="#313244",
            hover_color="#45475A",
            command=self.destroy
        )
        self.btn_cancel.pack(side="left", padx=24, pady=15)

        self.btn_install = ctk.CTkButton(
            self.nav_frame,
            text="🚀 원클릭 통합 설치 시작",
            font=ctk.CTkFont(size=15, weight="bold"),
            width=220,
            height=40,
            fg_color="#89B4FA",
            text_color="#11111B",
            hover_color="#B4BEFE",
            command=self._on_install_click
        )
        self.btn_install.pack(side="right", padx=24, pady=12)

        # Center Content Container Frame
        self.content_container = ctk.CTkFrame(self, corner_radius=0, fg_color="#181825")
        self.content_container.pack(fill="both", expand=True)

    def _clear_content_container(self):
        for child in self.content_container.winfo_children():
            child.destroy()

    def _show_step(self, step):
        self.current_step = step
        self._clear_content_container()

        if step == 1:
            self._render_step1_overview()
        elif step == 2:
            self._render_step2_installing()
        elif step == 3:
            self._render_step3_finish()

    # Page 1: Intuitive Overview & Target Path Setup
    def _render_step1_overview(self):
        self.header_title.configure(text="⚡ HACKERBOARD 1~14주차 원클릭 통합 설치기")
        self.header_subtitle.configure(text="버튼 클릭 한 번으로 교수님의 전체 실습 소스 및 외부 라이브러리가 아두이노 IDE에 설치됩니다.")
        self.status_badge.configure(text=" 🟢 통합 설치 준비 완료 ", text_color="#A6E3A1")

        self.btn_install.configure(state="normal", text="🚀 원클릭 통합 설치 시작")
        self.btn_cancel.configure(state="normal", text="종료")

        main_frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        main_frame.pack(fill="both", expand=True, padx=32, pady=20)

        # Included Modules Grid Container
        grid_title = ctk.CTkLabel(
            main_frame,
            text="📦 일괄 자동 포함되는 1~14주차 주요 실습 및 라이브러리 목록:",
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color="#CDD6F4"
        )
        grid_title.pack(anchor="w", pady=(0, 10))

        grid_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
        grid_frame.pack(fill="x", pady=(0, 16))

        # Module Cards
        cards_data = [
            ("💡 기초 사물인터넷 모듈", "Basic LED, RGB LED, Buzzer,\nLCD, avrdude 펌웨어 플래셔", "#313244"),
            ("📡 무선통신 해킹 모듈", "RF_TX/RX 주파수 해킹,\nVirtualWire 전용 라이브러리", "#313244"),
            ("🔑 스마트키 & 하드웨어", "RFID/NFC (MFRC522),\nUSB Keylogger 키로거 인젝션", "#313244"),
            ("🚗 차량 & 산업통신 모듈", "BLE 블루투스, AP 공유기,\nModBus, CAN 버스 제어 해킹", "#313244"),
        ]

        for idx, (c_title, c_desc, c_bg) in enumerate(cards_data):
            r = idx // 2
            c = idx % 2
            card = ctk.CTkFrame(grid_frame, corner_radius=10, fg_color=c_bg)
            card.grid(row=r, column=c, padx=8, pady=6, sticky="nsew")
            grid_frame.columnconfigure(c, weight=1)

            ctk.CTkLabel(
                card,
                text=c_title,
                font=ctk.CTkFont(size=13, weight="bold"),
                text_color="#89B4FA"
            ).pack(anchor="w", padx=14, pady=(10, 2))

            ctk.CTkLabel(
                card,
                text=c_desc,
                font=ctk.CTkFont(size=11),
                text_color="#BAC2DE",
                justify="left"
            ).pack(anchor="w", padx=14, pady=(0, 10))

        # Target Folder Path Section
        path_card = ctk.CTkFrame(main_frame, corner_radius=10, fg_color="#1E1E2E")
        path_card.pack(fill="x", pady=4)

        ctk.CTkLabel(
            path_card,
            text="📂 아두이노 IDE 라이브러리 설치 위치 (Arduino IDE Libraries Path):",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#CDD6F4"
        ).pack(anchor="w", padx=16, pady=(10, 2))

        entry_box = ctk.CTkFrame(path_card, fg_color="transparent")
        entry_box.pack(fill="x", padx=16, pady=(0, 6))

        entry = ctk.CTkEntry(
            entry_box,
            textvariable=self.target_path_var,
            font=ctk.CTkFont(size=12),
            fg_color="#313244",
            border_color="#45475A"
        )
        entry.pack(side="left", fill="x", expand=True, padx=(0, 8))

        btn_browse = ctk.CTkButton(
            entry_box,
            text="경로 변경...",
            width=100,
            fg_color="#45475A",
            hover_color="#585B70",
            command=self._browse_folder
        )
        btn_browse.pack(side="right")

        ctk.CTkLabel(
            path_card,
            text="💡 자동 감지됨: 해당 경로에 교수님 소스가 배치되며, 아두이노 IDE가 즉시 인식합니다.",
            font=ctk.CTkFont(size=11),
            text_color="#A6E3A1"
        ).pack(anchor="w", padx=16, pady=(0, 10))

    def _browse_folder(self):
        chosen = filedialog.askdirectory(initialdir=self.target_path_var.get())
        if chosen:
            self.target_path_var.set(chosen)

    # Page 2: Real-Time Installation Progress
    def _render_step2_installing(self):
        self.header_title.configure(text="⏳ 교수님 소스코드 & 외부 라이브러리 일괄 연동 중")
        self.header_subtitle.configure(text="전체 소스코드를 복사하고 아두이노 IDE 예제 메뉴[파일 -> 예제] 인식 구조로 자동 변환합니다.")
        self.status_badge.configure(text=" ⚡ 소스 배치 중... ", text_color="#FAB387")

        self.btn_install.configure(state="disabled", text="⏳ 통합 설치 진행 중...")
        self.btn_cancel.configure(state="disabled")

        frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=32, pady=20)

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

        self.log_text = ctk.CTkTextbox(
            frame,
            font=ctk.CTkFont(family="Consolas", size=11),
            fg_color="#11131F",
            text_color="#CDD6F4",
            wrap="word"
        )
        self.log_text.pack(fill="both", expand=True, pady=4)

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
            self.after(0, self._append_log_line, level, msg)

        try:
            res = engine.run_installation(progress_callback=progress_cb, log_callback=log_cb)
            self.after(0, self._on_install_complete, True, res)
        except Exception as e:
            self.after(0, self._on_install_complete, False, str(e))

    def _update_install_progress(self, ratio, msg):
        self.progress_bar.set(ratio)
        self.lbl_status.configure(text=msg)

    def _append_log_line(self, level, msg):
        timestamp = time.strftime("%H:%M:%S")
        self.log_text.configure(state="normal")
        self.log_text.insert("end", f"[{timestamp}] [{level}] {msg}\n")
        self.log_text.see("end")
        self.log_text.configure(state="disabled")

    def _on_install_complete(self, success, result):
        if success:
            self.installed_result = result
            self._show_step(3)
        else:
            messagebox.showerror("설치 오류", f"설치 중 오류가 발생했습니다:\n{result}")
            self._show_step(1)

    # Page 3: Intuitive Finish & Usage Guide
    def _render_step3_finish(self):
        self.header_title.configure(text="🎉 교수님 소스 & 외부 라이브러리 연동 완료!")
        self.header_subtitle.configure(text="아두이노 IDE를 열면 예제[파일 -> 예제] 및 라이브러리 메뉴에서 바로 사용 가능합니다.")
        self.status_badge.configure(text=" ✅ 연동 완료 ", text_color="#A6E3A1")

        self.btn_install.configure(state="normal", text="마침 (Finish)", command=self._on_finish_click)
        self.btn_cancel.configure(state="disabled")

        frame = ctk.CTkFrame(self.content_container, fg_color="transparent")
        frame.pack(fill="both", expand=True, padx=32, pady=24)

        success_box = ctk.CTkFrame(frame, corner_radius=10, fg_color="#1E1E2E")
        success_box.pack(fill="x", pady=(0, 16))

        ctk.CTkLabel(
            success_box,
            text="🎉 1~14주차 실무 소스 및 외부 라이브러리(VirtualWire 등) 배치 완료!",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color="#A6E3A1"
        ).pack(anchor="w", padx=20, pady=(16, 6))

        if self.installed_result:
            summary_txt = (
                f"・ 설치 경로: {self.installed_result['target_dir']}\n"
                f"・ 신규 복사된 소스: {self.installed_result['installed_count']}개 파일\n"
                f"・ 중복 제외(보존): {self.installed_result['skipped_count']}개 파일\n"
                f"・ 아두이노 IDE 수록 라이브러리: {len(self.installed_result.get('formatted_libs', []))}개 세트"
            )
        else:
            summary_txt = "설치가 정상적으로 완료되었습니다."

        ctk.CTkLabel(
            success_box,
            text=summary_txt,
            font=ctk.CTkFont(size=12),
            text_color="#CDD6F4",
            justify="left"
        ).pack(anchor="w", padx=20, pady=(0, 16))

        # Usage Guide Box
        guide_box = ctk.CTkFrame(frame, corner_radius=10, fg_color="#181825")
        guide_box.pack(fill="x", pady=4)

        ctk.CTkLabel(
            guide_box,
            text="💡 아두이노 IDE에서의 사용 안내:",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#89B4FA"
        ).pack(anchor="w", padx=16, pady=(12, 4))

        ctk.CTkLabel(
            guide_box,
            text="1. 아두이노 IDE를 실행합니다.\n"
                 "2. [스케치] ➔ [라이브러리 포함하기] 메뉴에서 교수님의 각 항목 라이브러리를 확인합니다.\n"
                 "3. [파일] ➔ [예제] 메뉴에 주차별로 추가된 예제 코드를 원클릭으로 열어 실행합니다.",
            font=ctk.CTkFont(size=12),
            text_color="#BAC2DE",
            justify="left"
        ).pack(anchor="w", padx=16, pady=(0, 12))

        chk_open = ctk.CTkCheckBox(
            frame,
            text="📂 마침 누를 때 아두이노 IDE 라이브러리 폴더 열기",
            variable=self.open_folder_var,
            font=ctk.CTkFont(size=12),
            text_color="#CDD6F4"
        )
        chk_open.pack(anchor="w", pady=12)

    def _on_install_click(self):
        target_p = self.target_path_var.get().strip()
        if not target_p:
            messagebox.showwarning("경고", "설치 경로를 입력해 주세요.")
            return
        self._show_step(2)

    def _on_finish_click(self):
        if self.open_folder_var.get() and self.installed_result:
            target_p = self.installed_result.get('target_dir')
            if target_p and os.path.exists(target_p):
                os.startfile(target_p)
        self.destroy()

def main():
    app = HackerBoardSetupWizardApp()
    app.mainloop()

if __name__ == "__main__":
    main()
