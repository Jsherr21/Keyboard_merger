"""
Keyboard Merger - Merges two Bluetooth keyboards into one virtual keyboard
Allows Alt codes and shortcuts to work across separate keyboard and numpad devices
"""

import ctypes
import time
import json
import os
from ctypes import wintypes
from collections import defaultdict
from typing import Dict, Set, Optional
import keyboard
from pynput import keyboard as pynput_keyboard

# Windows API constants
KEYEVENTF_EXTENDEDKEY = 0x0001
KEYEVENTF_KEYUP = 0x0002
KEYEVENTF_UNICODE = 0x0004
KEYEVENTF_SCANCODE = 0x0008

VK_SHIFT = 0x10
VK_CONTROL = 0x11
VK_MENU = 0x12  # Alt key

# Windows API structures
class KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", wintypes.WORD),
        ("wScan", wintypes.WORD),
        ("dwFlags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong))
    ]

class INPUT(ctypes.Structure):
    class _INPUT(ctypes.Union):
        _fields_ = [
            ("ki", KEYBDINPUT),
        ]
    _fields_ = [
        ("type", wintypes.DWORD),
        ("_input", _INPUT)
    ]

class KeyboardMerger:
    """Main class for merging two keyboard devices"""

    def __init__(self, config_file: str = "config.json"):
        self.config_file = config_file
        self.config = self.load_config()

        # Track key states across both devices
        self.pressed_keys: Set[str] = set()
        self.modifier_states: Dict[str, bool] = {
            'alt': False,
            'ctrl': False,
            'shift': False,
            'win': False
        }

        # Device mapping
        self.device_1_name = self.config.get('device_1', '')
        self.device_2_name = self.config.get('device_2', '')

        # Flag to prevent recursive input
        self.suppressing = False

        # Running state
        self.running = False

        print("Keyboard Merger initialized")
        print(f"Device 1: {self.device_1_name or 'Not configured'}")
        print(f"Device 2: {self.device_2_name or 'Not configured'}")

    def load_config(self) -> dict:
        """Load configuration from JSON file"""
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading config: {e}")
        return {}

    def save_config(self):
        """Save configuration to JSON file"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(self.config, f, indent=2)
            print(f"Configuration saved to {self.config_file}")
        except Exception as e:
            print(f"Error saving config: {e}")

    def configure_devices(self, device_1: str, device_2: str):
        """Configure which devices to merge"""
        self.device_1_name = device_1
        self.device_2_name = device_2
        self.config['device_1'] = device_1
        self.config['device_2'] = device_2
        self.save_config()

    def send_key_event(self, vk_code: int, is_keydown: bool):
        """Send a virtual key event using Windows API"""
        if self.suppressing:
            return

        # Create input structure
        inp = INPUT()
        inp.type = 1  # INPUT_KEYBOARD
        inp._input.ki = KEYBDINPUT()
        inp._input.ki.wVk = vk_code
        inp._input.ki.wScan = 0
        inp._input.ki.dwFlags = 0 if is_keydown else KEYEVENTF_KEYUP
        inp._input.ki.time = 0
        inp._input.ki.dwExtraInfo = None

        # Send the input
        ctypes.windll.user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(inp))

    def get_vk_code(self, key_name: str) -> Optional[int]:
        """Get Windows virtual key code from key name"""
        # Common key mappings
        vk_map = {
            'alt': VK_MENU,
            'ctrl': VK_CONTROL,
            'shift': VK_SHIFT,
            'left alt': 0xA4,
            'right alt': 0xA5,
            'left ctrl': 0xA2,
            'right ctrl': 0xA3,
            'left shift': 0xA0,
            'right shift': 0xA1,
            'left windows': 0x5B,
            'right windows': 0x5C,
        }

        # Check if it's a special key
        if key_name in vk_map:
            return vk_map[key_name]

        # For single characters, use VkKeyScan
        if len(key_name) == 1:
            result = ctypes.windll.user32.VkKeyScanW(ord(key_name))
            if result != -1:
                return result & 0xFF

        # Try to get VK code from keyboard library
        try:
            scan_code = keyboard.key_to_scan_codes(key_name)
            if scan_code:
                vk = ctypes.windll.user32.MapVirtualKeyW(scan_code[0], 1)
                return vk
        except:
            pass

        return None

    def on_key_event(self, event: keyboard.KeyboardEvent):
        """Handle keyboard events from both devices"""
        if self.suppressing:
            return

        # Get device name from event
        device_name = event.device if hasattr(event, 'device') else 'unknown'

        # Check if this event is from one of our configured devices
        if self.device_1_name and self.device_2_name:
            if device_name not in [self.device_1_name, self.device_2_name]:
                # Not from our devices, let it pass through
                return

        key_name = event.name.lower()
        is_keydown = event.event_type == keyboard.KEY_DOWN

        # Update modifier states
        if 'alt' in key_name:
            self.modifier_states['alt'] = is_keydown
        elif 'ctrl' in key_name:
            self.modifier_states['ctrl'] = is_keydown
        elif 'shift' in key_name:
            self.modifier_states['shift'] = is_keydown
        elif 'windows' in key_name or 'win' in key_name:
            self.modifier_states['win'] = is_keydown

        # Track pressed keys
        if is_keydown:
            self.pressed_keys.add(key_name)
        else:
            self.pressed_keys.discard(key_name)

        # Log the event
        if is_keydown:
            print(f"[{device_name}] Key pressed: {key_name} | Modifiers: {self.modifier_states}")

        # Suppress the original event
        try:
            keyboard.block_key(event.scan_code)
        except:
            pass

        # Send virtual key event
        vk_code = self.get_vk_code(key_name)
        if vk_code:
            self.send_key_event(vk_code, is_keydown)

    def start(self):
        """Start the keyboard merger"""
        if self.running:
            print("Keyboard merger is already running")
            return

        print("\n=== Keyboard Merger Started ===")
        print("Press Ctrl+C to stop")
        print("All keyboard inputs will be merged")
        print("=" * 40)

        self.running = True

        # Hook all keyboard events
        keyboard.hook(self.on_key_event, suppress=True)

        try:
            # Keep the program running
            keyboard.wait()
        except KeyboardInterrupt:
            print("\nStopping keyboard merger...")
        finally:
            self.stop()

    def stop(self):
        """Stop the keyboard merger"""
        if not self.running:
            return

        self.running = False
        keyboard.unhook_all()
        print("Keyboard merger stopped")

    @staticmethod
    def list_devices():
        """List all available keyboard devices"""
        print("\n=== Detecting Keyboard Devices ===")
        print("Press any key on each device to detect it...")
        print("Press Ctrl+C when done")

        detected_devices = set()

        def device_detector(event: keyboard.KeyboardEvent):
            device_name = event.device if hasattr(event, 'device') else 'unknown'
            if device_name not in detected_devices:
                detected_devices.add(device_name)
                print(f"\nDetected device: {device_name}")
                print(f"  Key pressed: {event.name}")

        keyboard.hook(device_detector)

        try:
            keyboard.wait()
        except KeyboardInterrupt:
            print("\n\nDevice detection stopped")
        finally:
            keyboard.unhook_all()

        print(f"\nTotal devices detected: {len(detected_devices)}")
        for i, device in enumerate(detected_devices, 1):
            print(f"  {i}. {device}")

        return list(detected_devices)


def main():
    """Main entry point"""
    import sys

    print("=" * 50)
    print("  Keyboard Merger - Bluetooth Keyboard & Numpad")
    print("=" * 50)

    merger = KeyboardMerger()

    if len(sys.argv) > 1:
        command = sys.argv[1].lower()

        if command == 'detect':
            # Detect devices
            devices = KeyboardMerger.list_devices()

        elif command == 'config':
            # Configure devices
            if len(sys.argv) >= 4:
                device_1 = sys.argv[2]
                device_2 = sys.argv[3]
                merger.configure_devices(device_1, device_2)
                print(f"\nConfigured devices:")
                print(f"  Device 1: {device_1}")
                print(f"  Device 2: {device_2}")
            else:
                print("\nUsage: python keyboard_merger.py config <device1> <device2>")
                print("\nTip: Run 'python keyboard_merger.py detect' first to find device names")

        elif command == 'start':
            # Start merging
            merger.start()

        else:
            print(f"\nUnknown command: {command}")
            print_help()
    else:
        # Default: start merging
        print("\nStarting keyboard merger with current configuration...")
        print("(Run with 'detect' to find devices, or 'config' to configure)")
        merger.start()


def print_help():
    """Print help message"""
    print("\nUsage:")
    print("  python keyboard_merger.py detect          - Detect available keyboard devices")
    print("  python keyboard_merger.py config <d1> <d2> - Configure devices to merge")
    print("  python keyboard_merger.py start            - Start merging keyboards")
    print("  python keyboard_merger.py                  - Start with current config")
    print("\nExample workflow:")
    print("  1. python keyboard_merger.py detect")
    print("  2. python keyboard_merger.py config 'Device1' 'Device2'")
    print("  3. python keyboard_merger.py start")


if __name__ == "__main__":
    main()
