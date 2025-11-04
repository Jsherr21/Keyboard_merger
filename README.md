# Keyboard Merger

Merge two separate Bluetooth keyboards (keyboard + numpad) so Windows treats them as a single unified keyboard. Perfect for Alt codes, keyboard shortcuts, and seamless typing across devices!

## Features

- **Seamless Integration**: Merge any two Bluetooth keyboards into one virtual device
- **Alt Code Support**: Hold Alt on your main keyboard and type numbers on your numpad
- **Modifier Key Synchronization**: All modifier keys (Alt, Ctrl, Shift, Win) work across both devices
- **Easy Configuration**: GUI and CLI interfaces for device setup
- **Real-time Monitoring**: See key presses from both devices in real-time
- **Persistent Config**: Save your device configuration for quick startup

## Use Cases

- **Alt Codes**: Hold Alt on keyboard, type codes on numpad (e.g., Alt+0169 for ©)
- **Gaming**: Use WASD on keyboard while accessing numbers on numpad
- **Productivity**: Keep numpad separate for calculator use while typing
- **Ergonomics**: Position keyboard and numpad for optimal comfort

## Requirements

- Windows 10 or later
- Python 3.7 or higher
- Administrator privileges (required for low-level keyboard hooks)
- Two Bluetooth keyboards (or keyboard + numpad)

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/Keyboard_merger.git
cd Keyboard_merger
```

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 3. Run as Administrator

**Important**: The application requires administrator privileges to intercept keyboard inputs.

Right-click Command Prompt or PowerShell and select "Run as administrator"

## Quick Start

### Option A: GUI (Recommended)

1. Launch the GUI:
```bash
python keyboard_merger_gui.py
```

2. Follow the on-screen steps:
   - Click "Start Device Detection"
   - Press keys on each device to detect them
   - Click "Stop Detection"
   - Select your main keyboard and numpad from the dropdowns
   - Click "Save Configuration"
   - Click "Start Keyboard Merger"

### Option B: Command Line

1. Detect your devices:
```bash
python keyboard_merger.py detect
```
Press keys on each device, then press Ctrl+C when done.

2. Configure devices:
```bash
python keyboard_merger.py config "Device1Name" "Device2Name"
```

3. Start merging:
```bash
python keyboard_merger.py start
```

## Usage Examples

### Alt Codes
Once running, you can use Alt codes across devices:
- Hold **Alt** on your main keyboard
- Type **0169** on your numpad
- Release **Alt** to get: ©

### Keyboard Shortcuts
All shortcuts work across devices:
- **Ctrl** on keyboard + **C** on numpad = Copy (if numpad has letters)
- **Alt** on keyboard + **F4** on numpad = Close window
- Any modifier key combination works!

## Configuration

Configuration is stored in `config.json`:

```json
{
  "device_1": "HID Keyboard Device",
  "device_2": "Bluetooth Numpad"
}
```

You can manually edit this file or use the GUI/CLI to configure.

## Troubleshooting

### Issue: "No devices detected"
**Solution**:
- Make sure both devices are connected via Bluetooth
- Press keys on each device during detection
- Check Windows Device Manager to verify devices are working

### Issue: "Permission denied" or "Access denied"
**Solution**:
- Run Command Prompt or PowerShell as Administrator
- The application needs elevated privileges to intercept keyboard inputs

### Issue: Keys not registering
**Solution**:
- Stop and restart the merger
- Re-detect devices in case device names changed
- Check that both devices are configured correctly

### Issue: Duplicate key presses
**Solution**:
- Make sure you're not running multiple instances
- Restart the application
- Check that device names are unique

## How It Works

1. **Device Detection**: The app monitors all keyboard events and identifies unique devices
2. **Input Interception**: Low-level keyboard hooks capture events from both devices
3. **State Management**: Tracks modifier keys (Alt, Ctrl, Shift) across both keyboards
4. **Virtual Input**: Sends merged events to Windows using SendInput API
5. **Suppression**: Original events are suppressed to prevent double inputs

## Technical Details

- Uses Python `keyboard` library for low-level hooks
- Windows `SendInput` API for virtual keyboard events
- Multi-threaded design for responsive GUI
- Event suppression to prevent duplicate inputs

## Limitations

- Windows only (uses Windows-specific APIs)
- Requires administrator privileges
- May not work with some games that use anti-cheat systems
- Some special keys may not be fully supported

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## License

See LICENSE file for details.

## Disclaimer

This software is provided as-is. Use at your own risk. Always ensure you have proper permissions for any devices you're using with this software.
