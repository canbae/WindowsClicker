import tkinter as tk
from tkinter import ttk, messagebox
import pyautogui
import threading
import time
import keyboard
import pygetwindow as gw

class AutoClicker:
    def __init__(self, root):
        self.root = root
        self.root.title("Auto Clicker Pro")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        
        # Variables
        self.clicking = False
        self.click_thread = None
        self.selected_window = None
        
        # Theme colors
        self.bg_color = "#1e1e2e"
        self.fg_color = "#cdd6f4"
        self.accent_color = "#89b4fa"
        self.button_color = "#313244"
        self.success_color = "#a6e3a1"
        self.danger_color = "#f38ba8"
        
        self.setup_ui()
        self.setup_hotkeys()
        
    def setup_ui(self):
        self.root.configure(bg=self.bg_color)
        
        # Title
        title_frame = tk.Frame(self.root, bg=self.bg_color)
        title_frame.pack(pady=20)
        
        title_label = tk.Label(
            title_frame,
            text="⚡ Auto Clicker Pro",
            font=("Segoe UI", 24, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        )
        title_label.pack()
        
        subtitle_label = tk.Label(
            title_frame,
            text="Fast & Precise Clicking Tool",
            font=("Segoe UI", 10),
            bg=self.bg_color,
            fg=self.fg_color
        )
        subtitle_label.pack()
        
        # Ana container
        main_frame = tk.Frame(self.root, bg=self.bg_color)
        main_frame.pack(padx=30, pady=10, fill="both", expand=True)
        
        # Window Selection
        window_frame = tk.LabelFrame(
            main_frame,
            text="🪟 Window Selection",
            font=("Segoe UI", 11, "bold"),
            bg=self.bg_color,
            fg=self.fg_color,
            bd=2,
            relief="groove"
        )
        window_frame.pack(fill="x", pady=10)
        
        self.window_listbox = tk.Listbox(
            window_frame,
            height=5,
            bg=self.button_color,
            fg=self.fg_color,
            selectbackground=self.accent_color,
            selectforeground=self.bg_color,
            font=("Segoe UI", 9),
            bd=0,
            highlightthickness=0
        )
        self.window_listbox.pack(padx=10, pady=10, fill="x")
        
        refresh_btn = tk.Button(
            window_frame,
            text="🔄 Refresh Windows",
            command=self.refresh_windows,
            bg=self.button_color,
            fg=self.fg_color,
            font=("Segoe UI", 10),
            bd=0,
            padx=15,
            pady=8,
            cursor="hand2",
            activebackground=self.accent_color,
            activeforeground=self.bg_color
        )
        refresh_btn.pack(padx=10, pady=(0, 10))
        
        # Clicking Speed
        speed_frame = tk.LabelFrame(
            main_frame,
            text="⚡ Clicking Speed",
            font=("Segoe UI", 11, "bold"),
            bg=self.bg_color,
            fg=self.fg_color,
            bd=2,
            relief="groove"
        )
        speed_frame.pack(fill="x", pady=10)
        
        speed_inner = tk.Frame(speed_frame, bg=self.bg_color)
        speed_inner.pack(padx=10, pady=10)
        
        tk.Label(
            speed_inner,
            text="Clicks per Second:",
            font=("Segoe UI", 10),
            bg=self.bg_color,
            fg=self.fg_color
        ).grid(row=0, column=0, padx=5, sticky="w")
        
        self.speed_var = tk.StringVar(value="10")
        self.speed_entry = tk.Entry(
            speed_inner,
            textvariable=self.speed_var,
            width=15,
            font=("Segoe UI", 10),
            bg=self.button_color,
            fg=self.fg_color,
            insertbackground=self.fg_color,
            bd=2,
            relief="flat"
        )
        self.speed_entry.grid(row=0, column=1, padx=5)
        
        tk.Label(
            speed_inner,
            text="(1-1,000,000)",
            font=("Segoe UI", 9),
            bg=self.bg_color,
            fg=self.fg_color
        ).grid(row=0, column=2, padx=5)
        
        # Speed Boost Presets
        boost_label = tk.Label(
            speed_frame,
            text="⚡ Speed Boost Presets:",
            font=("Segoe UI", 10, "bold"),
            bg=self.bg_color,
            fg=self.accent_color
        )
        boost_label.pack(pady=(10, 5))
        
        boost_frame = tk.Frame(speed_frame, bg=self.bg_color)
        boost_frame.pack(padx=10, pady=(0, 10))
        
        # Preset buttons
        presets = [
            ("10", 10),
            ("100", 100),
            ("1K", 1000),
            ("10K", 10000),
            ("100K", 100000),
            ("1M", 1000000)
        ]
        
        for i, (label, value) in enumerate(presets):
            btn = tk.Button(
                boost_frame,
                text=label,
                command=lambda v=value: self.set_speed(v),
                bg=self.button_color,
                fg=self.fg_color,
                font=("Segoe UI", 9, "bold"),
                bd=0,
                padx=12,
                pady=6,
                cursor="hand2",
                activebackground=self.accent_color,
                activeforeground=self.bg_color,
                width=6
            )
            btn.grid(row=0, column=i, padx=3)
        
        # Status
        status_frame = tk.Frame(main_frame, bg=self.bg_color)
        status_frame.pack(fill="x", pady=10)
        
        self.status_label = tk.Label(
            status_frame,
            text="● Ready",
            font=("Segoe UI", 12, "bold"),
            bg=self.bg_color,
            fg=self.fg_color
        )
        self.status_label.pack()
        
        # Control Buttons
        control_frame = tk.Frame(main_frame, bg=self.bg_color)
        control_frame.pack(pady=20)
        
        self.toggle_btn = tk.Button(
            control_frame,
            text="▶ START",
            command=self.toggle_clicking,
            bg=self.success_color,
            fg=self.bg_color,
            font=("Segoe UI", 14, "bold"),
            bd=0,
            padx=40,
            pady=15,
            cursor="hand2",
            activebackground=self.accent_color,
            activeforeground=self.bg_color
        )
        self.toggle_btn.pack()
        
        # Hotkey info
        hotkey_label = tk.Label(
            main_frame,
            text="Hotkey: F6 to Start/Stop",
            font=("Segoe UI", 9),
            bg=self.bg_color,
            fg=self.fg_color
        )
        hotkey_label.pack()
        
        # Load initial window list
        self.refresh_windows()
        
    def setup_hotkeys(self):
        keyboard.add_hotkey('f6', self.toggle_clicking)
        
    def set_speed(self, value):
        """Set clicking speed from preset buttons"""
        self.speed_var.set(str(value))
        
    def refresh_windows(self):
        self.window_listbox.delete(0, tk.END)
        windows = gw.getAllTitles()
        for window in windows:
            if window.strip():  # Skip empty titles
                self.window_listbox.insert(tk.END, window)
                
    def auto_click_loop(self):
        try:
            clicks_per_second = int(self.speed_var.get())
            if clicks_per_second < 1:
                clicks_per_second = 1
            elif clicks_per_second > 1000000:
                clicks_per_second = 1000000
                
            delay = 1.0 / clicks_per_second
            
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number!")
            self.clicking = False
            self.update_ui_state()
            return
            
        while self.clicking:
            try:
                # Activate selected window
                selection = self.window_listbox.curselection()
                if selection:
                    window_title = self.window_listbox.get(selection[0])
                    try:
                        window = gw.getWindowsWithTitle(window_title)[0]
                        if not window.isMinimized:
                            window.activate()
                    except:
                        pass
                
                # Click at current mouse position
                pyautogui.click()
                time.sleep(delay)
                
            except Exception as e:
                print(f"Click error: {e}")
                time.sleep(0.01)
                
    def toggle_clicking(self):
        if not self.clicking:
            # Start
            self.clicking = True
            self.click_thread = threading.Thread(target=self.auto_click_loop, daemon=True)
            self.click_thread.start()
        else:
            # Stop
            self.clicking = False
            
        self.update_ui_state()
        
    def update_ui_state(self):
        if self.clicking:
            self.toggle_btn.config(
                text="⏸ STOP",
                bg=self.danger_color
            )
            self.status_label.config(
                text="● Running...",
                fg=self.success_color
            )
        else:
            self.toggle_btn.config(
                text="▶ START",
                bg=self.success_color
            )
            self.status_label.config(
                text="● Ready",
                fg=self.fg_color
            )

def main():
    root = tk.Tk()
    app = AutoClicker(root)
    root.mainloop()

if __name__ == "__main__":
    main()
