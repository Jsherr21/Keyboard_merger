"""
Keyboard Merger GUI - Easy-to-use interface for keyboard merging
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import threading
import sys
import time
from keyboard_merger import KeyboardMerger
import keyboard


class KeyboardMergerGUI:
    """GUI application for Keyboard Merger"""

    def __init__(self, root):
        self.root = root
        self.root.title("Keyboard Merger - Bluetooth Keyboard & Numpad")
        self.root.geometry("700x600")
        self.root.resizable(True, True)

        self.merger = KeyboardMerger()
        self.is_running = False
        self.detection_thread = None
        self.merger_thread = None
        self.detected_devices = []

        self.setup_ui()

    def setup_ui(self):
        """Setup the user interface"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)

        # Title
        title_label = ttk.Label(
            main_frame,
            text="Keyboard Merger",
            font=("Arial", 16, "bold")
        )
        title_label.grid(row=0, column=0, pady=(0, 10))

        subtitle_label = ttk.Label(
            main_frame,
            text="Merge Bluetooth Keyboard and Numpad into One Device",
            font=("Arial", 10)
        )
        subtitle_label.grid(row=1, column=0, pady=(0, 20))

        # Device Detection Section
        detection_frame = ttk.LabelFrame(main_frame, text="Device Detection", padding="10")
        detection_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        detection_frame.columnconfigure(0, weight=1)

        ttk.Label(
            detection_frame,
            text="Step 1: Detect your keyboard devices"
        ).grid(row=0, column=0, sticky=tk.W, pady=(0, 5))

        detect_btn = ttk.Button(
            detection_frame,
            text="Start Device Detection",
            command=self.start_detection
        )
        detect_btn.grid(row=1, column=0, pady=(0, 10))

        ttk.Label(
            detection_frame,
            text="Press keys on each device to detect them. Click 'Stop Detection' when done.",
            font=("Arial", 8),
            foreground="gray"
        ).grid(row=2, column=0, sticky=tk.W)

        self.stop_detect_btn = ttk.Button(
            detection_frame,
            text="Stop Detection",
            command=self.stop_detection,
            state=tk.DISABLED
        )
        self.stop_detect_btn.grid(row=3, column=0, pady=(5, 0))

        # Device Selection Section
        selection_frame = ttk.LabelFrame(main_frame, text="Device Configuration", padding="10")
        selection_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        selection_frame.columnconfigure(1, weight=1)

        ttk.Label(
            selection_frame,
            text="Step 2: Select your devices"
        ).grid(row=0, column=0, columnspan=2, sticky=tk.W, pady=(0, 10))

        ttk.Label(selection_frame, text="Main Keyboard:").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.device1_combo = ttk.Combobox(selection_frame, state="readonly")
        self.device1_combo.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)

        ttk.Label(selection_frame, text="Numpad:").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.device2_combo = ttk.Combobox(selection_frame, state="readonly")
        self.device2_combo.grid(row=2, column=1, sticky=(tk.W, tk.E), padx=(10, 0), pady=5)

        save_config_btn = ttk.Button(
            selection_frame,
            text="Save Configuration",
            command=self.save_configuration
        )
        save_config_btn.grid(row=3, column=0, columnspan=2, pady=(10, 0))

        # Load existing configuration
        self.load_existing_config()

        # Control Section
        control_frame = ttk.LabelFrame(main_frame, text="Keyboard Merger Control", padding="10")
        control_frame.grid(row=4, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        control_frame.columnconfigure(0, weight=1)

        ttk.Label(
            control_frame,
            text="Step 3: Start merging keyboards"
        ).grid(row=0, column=0, sticky=tk.W, pady=(0, 10))

        self.start_btn = ttk.Button(
            control_frame,
            text="Start Keyboard Merger",
            command=self.start_merger
        )
        self.start_btn.grid(row=1, column=0, pady=(0, 5))

        self.stop_btn = ttk.Button(
            control_frame,
            text="Stop Keyboard Merger",
            command=self.stop_merger,
            state=tk.DISABLED
        )
        self.stop_btn.grid(row=2, column=0)

        # Status Section
        status_frame = ttk.LabelFrame(main_frame, text="Status Log", padding="10")
        status_frame.grid(row=5, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        status_frame.columnconfigure(0, weight=1)
        status_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(5, weight=1)

        self.log_text = scrolledtext.ScrolledText(
            status_frame,
            height=10,
            width=70,
            state=tk.DISABLED,
            wrap=tk.WORD
        )
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Status bar
        self.status_label = ttk.Label(
            main_frame,
            text="Ready",
            relief=tk.SUNKEN,
            anchor=tk.W
        )
        self.status_label.grid(row=6, column=0, sticky=(tk.W, tk.E))

        self.log("Application started. Follow the steps above to configure and start merging.")

    def log(self, message: str):
        """Add message to log"""
        self.log_text.configure(state=tk.NORMAL)
        timestamp = time.strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
        self.log_text.configure(state=tk.DISABLED)

    def update_status(self, status: str):
        """Update status bar"""
        self.status_label.config(text=status)

    def load_existing_config(self):
        """Load existing configuration if available"""
        if self.merger.device_1_name and self.merger.device_2_name:
            self.device1_combo.set(self.merger.device_1_name)
            self.device2_combo.set(self.merger.device_2_name)
            self.log(f"Loaded configuration: {self.merger.device_1_name} + {self.merger.device_2_name}")

    def start_detection(self):
        """Start device detection"""
        self.log("Starting device detection...")
        self.log("Press keys on each of your devices to detect them.")
        self.update_status("Detecting devices...")

        self.detected_devices = []
        self.stop_detect_btn.config(state=tk.NORMAL)

        def detection_worker():
            detected = set()

            def device_detector(event):
                device_name = event.device if hasattr(event, 'device') else 'unknown'
                if device_name not in detected:
                    detected.add(device_name)
                    self.root.after(0, lambda: self.log(f"Detected device: {device_name}"))

            keyboard.hook(device_detector)

            # Keep detecting until stopped
            while self.detection_thread and self.detection_thread.is_alive():
                time.sleep(0.1)

            keyboard.unhook_all()

            # Update UI with detected devices
            self.detected_devices = list(detected)
            self.root.after(0, self.finish_detection)

        self.detection_thread = threading.Thread(target=detection_worker, daemon=True)
        self.detection_thread.start()

    def stop_detection(self):
        """Stop device detection"""
        if self.detection_thread and self.detection_thread.is_alive():
            self.detection_thread = None
            time.sleep(0.2)

        self.finish_detection()

    def finish_detection(self):
        """Finish detection and update UI"""
        self.stop_detect_btn.config(state=tk.DISABLED)
        self.log(f"Detection stopped. Found {len(self.detected_devices)} device(s).")
        self.update_status("Detection complete")

        # Update comboboxes
        self.device1_combo['values'] = self.detected_devices
        self.device2_combo['values'] = self.detected_devices

        if len(self.detected_devices) >= 2:
            self.log("Please select which device is your main keyboard and which is your numpad.")
        elif len(self.detected_devices) == 1:
            self.log("Warning: Only one device detected. Make sure both devices are connected.")
        else:
            self.log("No devices detected. Make sure you pressed keys during detection.")

    def save_configuration(self):
        """Save device configuration"""
        device1 = self.device1_combo.get()
        device2 = self.device2_combo.get()

        if not device1 or not device2:
            messagebox.showwarning(
                "Configuration Error",
                "Please select both main keyboard and numpad devices."
            )
            return

        if device1 == device2:
            messagebox.showwarning(
                "Configuration Error",
                "Main keyboard and numpad must be different devices."
            )
            return

        self.merger.configure_devices(device1, device2)
        self.log(f"Configuration saved:")
        self.log(f"  Main Keyboard: {device1}")
        self.log(f"  Numpad: {device2}")
        self.update_status("Configuration saved")

        messagebox.showinfo(
            "Configuration Saved",
            "Device configuration has been saved.\nYou can now start the keyboard merger."
        )

    def start_merger(self):
        """Start the keyboard merger"""
        if not self.merger.device_1_name or not self.merger.device_2_name:
            messagebox.showwarning(
                "Configuration Required",
                "Please configure devices before starting the merger."
            )
            return

        if self.is_running:
            self.log("Keyboard merger is already running.")
            return

        self.is_running = True
        self.start_btn.config(state=tk.DISABLED)
        self.stop_btn.config(state=tk.NORMAL)
        self.update_status("Keyboard merger is running")

        self.log("=" * 50)
        self.log("KEYBOARD MERGER STARTED")
        self.log(f"Merging: {self.merger.device_1_name} + {self.merger.device_2_name}")
        self.log("Your keyboard and numpad are now merged!")
        self.log("Try Alt codes: Hold Alt on keyboard, type numbers on numpad")
        self.log("=" * 50)

        def merger_worker():
            # Hook keyboard events
            def on_event(event):
                device = event.device if hasattr(event, 'device') else 'unknown'
                if event.event_type == keyboard.KEY_DOWN:
                    msg = f"[{device}] {event.name}"
                    self.root.after(0, lambda: self.log(msg))

            keyboard.hook(on_event, suppress=True)

            # Keep running
            while self.is_running:
                time.sleep(0.1)

            keyboard.unhook_all()

        self.merger_thread = threading.Thread(target=merger_worker, daemon=True)
        self.merger_thread.start()

    def stop_merger(self):
        """Stop the keyboard merger"""
        if not self.is_running:
            return

        self.is_running = False
        time.sleep(0.2)

        keyboard.unhook_all()

        self.start_btn.config(state=tk.NORMAL)
        self.stop_btn.config(state=tk.DISABLED)
        self.update_status("Keyboard merger stopped")

        self.log("=" * 50)
        self.log("KEYBOARD MERGER STOPPED")
        self.log("=" * 50)


def main():
    """Main entry point for GUI"""
    root = tk.Tk()
    app = KeyboardMergerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
