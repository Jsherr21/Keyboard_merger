# Quick Start Guide

Get up and running with Keyboard Merger in 5 minutes!

## Prerequisites

✅ Windows 10 or later
✅ Two Bluetooth keyboards connected
✅ Python 3.7+ installed

## Installation (One-Time Setup)

### Step 1: Download

Download or clone this repository to your computer.

### Step 2: Install Dependencies

**Right-click** `install_dependencies.bat` and select **"Run as administrator"**

Or manually run:
```bash
pip install -r requirements.txt
```

## First Time Setup

### Step 1: Detect Your Devices

**Right-click** `detect_devices.bat` and select **"Run as administrator"**

Or run:
```bash
python keyboard_merger.py detect
```

- Press keys on your **main keyboard**
- Press keys on your **numpad**
- Press **Ctrl+C** when done
- **Write down the device names** shown

### Step 2: Launch GUI

**Right-click** `start_gui.bat` and select **"Run as administrator"**

Or run:
```bash
python keyboard_merger_gui.py
```

### Step 3: Configure

In the GUI:
1. Click **"Start Device Detection"**
2. Press keys on each device
3. Click **"Stop Detection"**
4. Select your **main keyboard** from dropdown
5. Select your **numpad** from dropdown
6. Click **"Save Configuration"**

### Step 4: Start Merging

Click **"Start Keyboard Merger"** button

**That's it!** Your keyboards are now merged! 🎉

## Quick Test

Open Notepad and test an Alt code:
1. Hold **Alt** on main keyboard
2. Type **0169** on numpad
3. Release **Alt**
4. You should see: **©**

## Daily Use

After initial setup, just:

**Right-click** `start_gui.bat` → **"Run as administrator"**

Then click **"Start Keyboard Merger"**

## Command Line (Advanced)

### Auto-start with saved config:
```bash
python keyboard_merger.py start
```

### Reconfigure devices:
```bash
python keyboard_merger.py config "Device1" "Device2"
```

## Common Alt Codes to Try

| Code | Symbol | Description |
|------|--------|-------------|
| Alt + 0169 | © | Copyright |
| Alt + 0174 | ® | Registered |
| Alt + 0153 | ™ | Trademark |
| Alt + 0188 | ¼ | One quarter |
| Alt + 0189 | ½ | One half |
| Alt + 0216 | Ø | O with slash |
| Alt + 1 | ☺ | Smiley |
| Alt + 3 | ♥ | Heart |
| Alt + 9834 | ♪ | Music note |

## Troubleshooting

### "Permission denied"
→ Make sure to **Run as Administrator**

### "No devices detected"
→ Press keys on both devices during detection

### "Python not found"
→ Install Python and check "Add to PATH"

### Keys doubled
→ Stop and restart the merger

## Need More Help?

- Read [INSTALL.md](INSTALL.md) for detailed installation
- Read [README.md](README.md) for complete documentation
- Read [TESTING.md](TESTING.md) for testing guide
- Check GitHub Issues for common problems

## Pro Tips

💡 **Create a desktop shortcut** to start_gui.bat for quick access
💡 **Add to Windows Startup** for automatic launch
💡 **Keep config.json** backed up
💡 **Test regularly** after Windows updates

---

**Enjoy seamless keyboard merging!** 🚀
