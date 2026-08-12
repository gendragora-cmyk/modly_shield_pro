import os
import sys
import traceback
import logging

LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "modly_shield_error.log")

def setup_error_logging():
    logging.basicConfig(
        filename=LOG_FILE,
        filemode="w",
        level=logging.DEBUG,
        format="%(asctime)s - %(levelname)s - %(message)s",
    )
    logging.info("=== Modly Shield Pro startup ===")
    logging.info(f"Python: {sys.version}")
    logging.info(f"Executable: {sys.executable}")
    logging.info(f"Frozen: {getattr(sys, 'frozen', False)}")

def log_exception(exc_type, exc_value, exc_tb):
    logging.error("Unhandled exception:", exc_info=(exc_type, exc_value, exc_tb))
    try:
        import tkinter as tk
        from tkinter import messagebox
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror(
            "Modly Shield Pro - Error",
            f"An unexpected error occurred:\n\n{exc_value}\n\n"
            f"Details were saved to:\n{LOG_FILE}"
        )
        root.destroy()
    except Exception:
        pass
    sys.exit(1)

setup_error_logging()
sys.excepthook = log_exception

if getattr(sys, "frozen", False):
    _meipass = sys._MEIPASS
    if _meipass and os.path.isdir(_meipass):
        os.environ["PATH"] = _meipass + os.pathsep + os.environ.get("PATH", "")

import glob
import subprocess
import threading
import tkinter as tk
from tkinter import messagebox
import customtkinter as ctk

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

THEMES = {
    "Blue":    {"fg": "#1F6AA5", "hover": "#144870"},
    "Green":   {"fg": "#2FA572", "hover": "#1F6E4C"},
    "Orange":  {"fg": "#D2691E", "hover": "#A0521A"},
    "Purple":  {"fg": "#7B52AB", "hover": "#5A3B80"},
}

EULA_TEXT = (
    "MODLY SHIELD - GUIDE & TERMS OF USE\n\n"
    "HOW TO USE:\n"
    "1. Always create a backup before accepting a Modly BETA update.\n"
    "2. If Modly crashes, use 'Boot Reset' and reinstall on top.\n"
    "3. Use 'Error Diagnostics' to investigate the cause of a failure before\n"
    "   deleting anything.\n\n"
    "EULA - FREEWARE LICENSE AGREEMENT (END USER LICENSE AGREEMENT)\n"
    "Last updated: 2026\n\n"
    "1. LICENSE GRANT\n"
    "This software ('Modly Shield Pro') is provided free of charge for personal\n"
    "and commercial use, 'AS IS', without any warranty of any kind, express or\n"
    "implied.\n\n"
    "2. DISCLAIMER\n"
    "The developer is not liable for data loss, models, configurations, Python\n"
    "environment corruption, or any direct or indirect damage resulting from the\n"
    "use of this tool, including (but not limited to) the use of the Restore and\n"
    "Boot Reset functions, which permanently remove directories from the file\n"
    "system.\n\n"
    "3. USAGE RECOMMENDATION\n"
    "It is the user's responsibility to maintain external backups of their data\n"
    "before using destructive functions (e.g., Boot Reset). This tool creates\n"
    "local backups on the same drive, which DOES NOT replace an external/cloud\n"
    "backup.\n\n"
    "4. DISTRIBUTION\n"
    "You are free to distribute, modify, and host this code under the terms of\n"
    "the MIT license included in the repository."
)


def get_icon_path():
    if getattr(sys, "frozen", False):
        base = os.path.dirname(sys.executable)
    else:
        base = os.path.dirname(__file__)
    return os.path.join(base, "icon.ico")


def apply_icon(window):
    icon_path = get_icon_path()
    if os.path.exists(icon_path):
        try:
            window.iconbitmap(icon_path)
        except Exception:
            pass


class SplashScreen(tk.Toplevel):
    def __init__(self, master):
        super().__init__(master)
        self.title("Modly Shield Pro")
        self.geometry("500x320")
        self.resizable(False, False)
        apply_icon(self)

        self.configure(bg="#1a1a1a")
        self.attributes("-transparentcolor", "#1a1a1a")
        self.overrideredirect(True)

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        frame = ctk.CTkFrame(self, corner_radius=20)
        frame.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        frame.grid_columnconfigure(0, weight=1)
        frame.grid_rowconfigure(1, weight=1)

        logo = ctk.CTkLabel(
            frame,
            text="🛡️",
            font=ctk.CTkFont(size=64),
        )
        logo.grid(row=0, column=0, pady=(30, 10))

        title = ctk.CTkLabel(
            frame,
            text="MODLY SHIELD PRO",
            font=ctk.CTkFont(size=24, weight="bold"),
        )
        title.grid(row=1, column=0, pady=(0, 5))

        subtitle = ctk.CTkLabel(
            frame,
            text="Professional Backup & Recovery Suite",
            font=ctk.CTkFont(size=14),
            text_color="gray",
        )
        subtitle.grid(row=2, column=0, pady=(0, 20))

        self.progress = ctk.CTkProgressBar(frame, mode="indeterminate")
        self.progress.grid(row=3, column=0, padx=40, pady=(0, 30), sticky="ew")
        self.progress.start()

        self._center_window()
        self.deiconify()

        self.after(1500, self._finish)

    def _center_window(self):
        self.update_idletasks()
        x = (self.winfo_screenwidth() - 500) // 2
        y = (self.winfo_screenheight() - 320) // 2
        self.geometry(f"500x320+{x}+{y}")

    def _finish(self):
        try:
            self.progress.stop()
            self.destroy()
        except Exception:
            pass


class ModlyShieldApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Modly AI Desktop Shield - Professional Suite v1.1")
        self.geometry("960x640")
        self.resizable(False, False)
        apply_icon(self)

        self.root_dir = os.path.dirname(os.path.abspath(__file__)) + os.sep
        self.backup_dir = os.path.join(self.root_dir, "Modly_Shield_Backup")

        if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
            self.root_dir = os.path.dirname(sys.executable) + os.sep
            self.backup_dir = os.path.join(self.root_dir, "Modly_Shield_Backup")
        self.appdata_dir = os.path.join(os.environ.get("APPDATA", ""), "modly-local-ai")
        self.current_theme = "Blue"

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self._build_sidebar()
        self._build_main_panel()

        self.log_to_terminal(
            "Modly Shield Pro started successfully.\nWaiting for user commands...\n" + "-" * 60 + "\n"
        )

        self.refresh_status_indicators()

    def _build_sidebar(self):
        self.sidebar_frame = ctk.CTkFrame(self, width=240, corner_radius=0)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_rowconfigure(9, weight=1)

        self.logo_label = ctk.CTkLabel(
            self.sidebar_frame, text="MODLY SHIELD", font=ctk.CTkFont(size=20, weight="bold")
        )
        self.logo_label.grid(row=0, column=0, padx=20, pady=(20, 0))
        self.sub_label = ctk.CTkLabel(
            self.sidebar_frame, text="Locally AI Guard", font=ctk.CTkFont(size=12), text_color="gray"
        )
        self.sub_label.grid(row=1, column=0, padx=20, pady=(0, 10))

        self.theme_menu = ctk.CTkOptionMenu(
            self.sidebar_frame,
            values=list(THEMES.keys()),
            command=self.apply_theme,
        )
        self.theme_menu.set(self.current_theme)
        self.theme_menu.grid(row=2, column=0, padx=20, pady=(0, 15), sticky="ew")

        self.status_frame = ctk.CTkFrame(self.sidebar_frame, fg_color="transparent")
        self.status_frame.grid(row=3, column=0, padx=20, pady=(0, 15), sticky="ew")

        self.lbl_modly_status = ctk.CTkLabel(
            self.status_frame, text="● Checking Modly folder...", font=ctk.CTkFont(size=11), anchor="w"
        )
        self.lbl_modly_status.pack(fill="x")

        self.lbl_backup_status = ctk.CTkLabel(
            self.status_frame, text="● Checking backup...", font=ctk.CTkFont(size=11), anchor="w"
        )
        self.lbl_backup_status.pack(fill="x", pady=(4, 0))

        self.btn_backup = ctk.CTkButton(
            self.sidebar_frame, text="🛡️ Create/Update Backup", command=self.start_backup, anchor="w"
        )
        self.btn_backup.grid(row=4, column=0, padx=20, pady=8, sticky="ew")

        self.btn_restore_fast = ctk.CTkButton(
            self.sidebar_frame, text="⚡ Quick Restore", command=self.start_restore_fast, anchor="w"
        )
        self.btn_restore_fast.grid(row=5, column=0, padx=20, pady=8, sticky="ew")

        self.btn_restore_deep = ctk.CTkButton(
            self.sidebar_frame,
            text="🔥 Boot Reset",
            command=self.start_restore_deep,
            fg_color="#A30000",
            hover_color="#7A0000",
            anchor="w",
        )
        self.btn_restore_deep.grid(row=6, column=0, padx=20, pady=8, sticky="ew")

        self.btn_diagnostico = ctk.CTkButton(
            self.sidebar_frame, text="🔍 Error Diagnostics", command=self.start_diagnostico, anchor="w"
        )
        self.btn_diagnostico.grid(row=7, column=0, padx=20, pady=8, sticky="ew")

        self.btn_help = ctk.CTkButton(
            self.sidebar_frame,
            text="❓ Help / License",
            fg_color="transparent",
            border_width=1,
            command=self.show_help,
            anchor="w",
        )
        self.btn_help.grid(row=10, column=0, padx=20, pady=20, sticky="ew")

        self._themeable_buttons = [self.btn_backup, self.btn_restore_fast, self.btn_diagnostico, self.theme_menu]
        self.apply_theme(self.current_theme)

    def _build_main_panel(self):
        self.main_frame = ctk.CTkFrame(self, corner_radius=15)
        self.main_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        self.main_frame.grid_columnconfigure(0, weight=1)
        self.main_frame.grid_rowconfigure(2, weight=1)

        self.status_title = ctk.CTkLabel(
            self.main_frame, text="Real-Time Monitoring Console", font=ctk.CTkFont(size=16, weight="bold")
        )
        self.status_title.grid(row=0, column=0, padx=20, pady=(15, 5), sticky="w")

        self.progress_bar = ctk.CTkProgressBar(self.main_frame, mode="indeterminate")
        self.progress_bar.grid(row=1, column=0, padx=20, pady=(0, 10), sticky="ew")
        self.progress_bar.set(0)
        self.progress_bar.stop()

        self.terminal = ctk.CTkTextbox(
            self.main_frame,
            font=ctk.CTkFont(family="Consolas", size=12),
            text_color="#00FF00",
            fg_color="#101010",
            border_width=1,
            border_color="#333333",
        )
        self.terminal.grid(row=2, column=0, padx=20, pady=10, sticky="nsew")

    def apply_theme(self, theme_name):
        palette = THEMES.get(theme_name)
        if not palette:
            return
        self.current_theme = theme_name
        for widget in getattr(self, "_themeable_buttons", []):
            try:
                widget.configure(fg_color=palette["fg"], hover_color=palette["hover"])
            except Exception:
                pass

    def log_to_terminal(self, text):
        def _write():
            self.terminal.configure(state="normal")
            self.terminal.insert(tk.END, text)
            self.terminal.see(tk.END)
            self.terminal.configure(state="disabled")
        self.after(0, _write)

    def set_progress_active(self, active: bool):
        def _update():
            if active:
                self.progress_bar.configure(mode="indeterminate")
                self.progress_bar.start()
            else:
                self.progress_bar.stop()
                self.progress_bar.set(0)
        self.after(0, _update)

    def set_buttons_enabled(self, enabled: bool):
        state = "normal" if enabled else "disabled"
        def _update():
            for b in (self.btn_backup, self.btn_restore_fast, self.btn_restore_deep, self.btn_diagnostico):
                b.configure(state=state)
        self.after(0, _update)

    def run_command_in_background(self, target_function):
        def _wrapper():
            self.set_buttons_enabled(False)
            self.set_progress_active(True)
            try:
                target_function()
            finally:
                self.set_progress_active(False)
                self.set_buttons_enabled(True)
                self.refresh_status_indicators()
        threading.Thread(target=_wrapper, daemon=True).start()

    def refresh_status_indicators(self):
        target_folders = ["Documents", "extensions", "models", "workflows", "workspace"]
        modly_detected = any(os.path.exists(os.path.join(self.root_dir, p)) for p in target_folders)

        def _update():
            if modly_detected:
                self.lbl_modly_status.configure(text="🟢 Modly folder detected", text_color="#3DDC84")
            else:
                self.lbl_modly_status.configure(text="🔴 Modly folder not found", text_color="#FF5C5C")

            if os.path.exists(self.backup_dir) and os.listdir(self.backup_dir):
                self.lbl_backup_status.configure(text="🟢 Backup found", text_color="#3DDC84")
            else:
                self.lbl_backup_status.configure(text="🟡 No backup yet", text_color="#E0C341")

        self.after(0, _update)

    def start_backup(self):
        if not self._check_modly_dir():
            return

        if os.path.exists(self.backup_dir) and os.listdir(self.backup_dir):
            answer = messagebox.askyesno(
                "Replace existing backup?",
                "A backup already exists in:\n\n"
                f"{self.backup_dir}\n\n"
                "This tool does NOT merge backups. "
                "To avoid errors and incomplete backups, the existing backup will be deleted and a new clean backup will be created.\n\n"
                "Do you want to proceed?",
            )
            if not answer:
                self.log_to_terminal("[CANCELLED] Backup cancelled by user.\n")
                return

        self.run_command_in_background(lambda: self._execute_backup(clean=True))

    def _execute_backup(self, clean=False):
        self.log_to_terminal("[INFO] Starting clean backup...\n")

        if clean and os.path.exists(self.backup_dir):
            self.log_to_terminal(f"[INFO] Removing old backup: {self.backup_dir}\n")
            try:
                import shutil
                shutil.rmtree(self.backup_dir, ignore_errors=True)
            except Exception as e:
                self.log_to_terminal(f"[ERROR] Could not remove old backup: {e}\n")
                return

        if not os.path.exists(self.backup_dir):
            os.makedirs(self.backup_dir)

        target_folders = ["Documents", "extensions", "models", "workflows", "workspace"]
        any_copied = False

        for folder in target_folders:
            source_path = os.path.join(self.root_dir, folder)
            dest_path = os.path.join(self.backup_dir, folder)
            if os.path.exists(source_path):
                self.log_to_terminal(f"[INFO] Backing up folder: {folder}...\n")
                cmd = [
                    "robocopy",
                    source_path,
                    dest_path,
                    "/E",
                    "/R:3",
                    "/W:5",
                ]
                process = subprocess.Popen(
                    cmd,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    text=True,
                    creationflags=subprocess.CREATE_NO_WINDOW,
                )
                for line in process.stdout:
                    self._log_robocopy_line(line, folder)
                process.wait()
                rc = process.returncode
                if rc not in (0, 1):
                    self.log_to_terminal(
                        f"[ERROR] robocopy failed for '{folder}' with exit code {rc}\n"
                    )
                else:
                    if rc == 1:
                        any_copied = True

        if not any_copied:
            self.log_to_terminal(
                "\n[WARNING] No files were copied. The source folders may be empty or the backup already exists.\n"
                + "=" * 50 + "\n"
            )
        else:
            self.log_to_terminal("\n[SUCCESS] Backup completed safely!\n" + "=" * 50 + "\n")

    def _log_robocopy_line(self, line: str, folder: str):
        line = line.strip()
        if not line:
            return
        lowered = line.lower()
        if any(key in lowered for key in ["error", "erro", "failed", "falha", "access denied", "acesso negado"]):
            self.log_to_terminal(f"[{folder}] {line}\n")
            return
        if any(line.startswith(prefix) for prefix in ["Total", "Files :", "Dirs  :", "Bytes  :", "--------", "=="]):
            self.log_to_terminal(f"[{folder}] {line}\n")
            return
        if "robocopy" in lowered:
            return

    def start_restore_fast(self):
        if not self._check_modly_dir():
            return
        dialog = messagebox.askyesno("Confirm", "Restore data from backup?")
        if dialog:
            self.run_command_in_background(self._execute_restore_fast)

    def _execute_restore_fast(self):
        if not os.path.exists(self.backup_dir):
            self.log_to_terminal("[ERROR] No backup found for restoration!\n")
            return

        self.log_to_terminal("[INFO] Restoring files to root folder...\n")
        cmd = [
            "robocopy",
            self.backup_dir,
            self.root_dir,
            "/E",
            "/R:3",
            "/W:5",
        ]
        process = subprocess.Popen(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            creationflags=subprocess.CREATE_NO_WINDOW,
        )
        for line in process.stdout:
            self._log_robocopy_line(line, "RESTORE")
        process.wait()
        self.log_to_terminal("\n[SUCCESS] Quick restore completed.\n" + "=" * 50 + "\n")

    def start_restore_deep(self):
        if not self._check_modly_dir():
            return
        dialog = messagebox.askyesno(
            "MAXIMUM ALERT", "This will delete the corrupted Python environment for Modly reinstallation. Confirm?"
        )
        if dialog:
            self.run_command_in_background(self._execute_restore_deep)

    def _execute_restore_deep(self):
        self.log_to_terminal("[ALERT] Removing corrupted Python engine from Modly AI...\n")

        targets = [
            os.path.join(self.root_dir, "resources", "api", ".venv"),
            os.path.join(self.root_dir, "resources", "python-embed"),
            os.path.join(self.root_dir, "dependencies"),
        ]

        for target in targets:
            if os.path.exists(target):
                self.log_to_terminal(f"[INFO] Removing unstable directory: {os.path.basename(target)}...\n")
                subprocess.run(f'rmdir /s /q "{target}"', shell=True)

        self.log_to_terminal("[INFO] Ensuring data protection (Running Quick Restore)...\n")
        self._execute_restore_fast()

        self.log_to_terminal("\n[ACTION REQUIRED] The broken system has been cleaned.\n")
        self.log_to_terminal("Open the Modly AI Desktop installer to reinstall the clean Python engine!\n")

    def start_diagnostico(self):
        self.run_command_in_background(self._execute_diagnostico)

    def _execute_diagnostico(self):
        self.log_to_terminal("[INFO] Searching for error.log files...\n")

        search_locations = [self.root_dir, self.appdata_dir]
        found = []

        for location in search_locations:
            if not location or not os.path.exists(location):
                continue
            pattern = os.path.join(location, "**", "error.log")
            found.extend(glob.glob(pattern, recursive=True))

        if not found:
            self.log_to_terminal("[INFO] No error.log files found in monitored locations.\n")
            self.log_to_terminal(f"  - {self.root_dir}\n")
            if self.appdata_dir:
                self.log_to_terminal(f"  - {self.appdata_dir}\n")
            return

        for log_path in found:
            self.log_to_terminal(f"\n[FOUND] {log_path}\n" + "-" * 50 + "\n")
            try:
                with open(log_path, "r", encoding="utf-8", errors="replace") as f:
                    lines = f.readlines()
                last_lines = lines[-20:] if len(lines) > 20 else lines
                for line in last_lines:
                    self.log_to_terminal(line if line.endswith("\n") else line + "\n")
            except Exception as e:
                self.log_to_terminal(f"[ERROR] Could not read file: {e}\n")

        self.log_to_terminal("\n[SUCCESS] Diagnostics complete.\n" + "=" * 50 + "\n")

    def show_help(self):
        help_window = ctk.CTkToplevel(self)
        help_window.title("Help & Freeware License")
        help_window.geometry("560x480")
        help_window.transient(self)
        help_window.grab_set()
        apply_icon(help_window)

        txt_box = ctk.CTkTextbox(help_window, wrap="word", font=ctk.CTkFont(size=12))
        txt_box.pack(padx=20, pady=20, fill="both", expand=True)
        txt_box.insert("0.0", EULA_TEXT)
        txt_box.configure(state="disabled")

    def _check_modly_dir(self):
        target_folders = ["Documents", "extensions", "models", "workflows", "workspace"]
        modly_detected = any(os.path.exists(os.path.join(self.root_dir, p)) for p in target_folders)

        if not modly_detected:
            messagebox.showerror(
                "Invalid Location",
                "This tool must be placed in the root folder of your Modly installation.\n\n"
                "The Modly folder is usually named 'Modly' and must contain the subfolders:\n"
                "Documents, extensions, models, workflows, and workspace.\n\n"
                "Place ModlyShieldPro.exe inside that folder and run it from there."
            )
            return False
        return True


if __name__ == "__main__":
    app = ModlyShieldApp()
    app.mainloop()
