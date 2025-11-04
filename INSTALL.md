# Installation Guide for Keyboard Merger

## Prerequisites

1. **Windows 10 or later**
2. **Python 3.7 or higher** - [Download Python](https://www.python.org/downloads/)
3. **Administrator privileges**

## Step-by-Step Installation

### 1. Install Python

If you don't have Python installed:

1. Download Python from [python.org](https://www.python.org/downloads/)
2. **Important**: Check "Add Python to PATH" during installation
3. Verify installation by opening Command Prompt and typing:
   ```
   python --version
   ```

### 2. Download Keyboard Merger

**Option A: Using Git**
```bash
git clone https://github.com/yourusername/Keyboard_merger.git
cd Keyboard_merger
```

**Option B: Download ZIP**
1. Download the ZIP file from GitHub
2. Extract it to a folder (e.g., `C:\KeyboardMerger`)
3. Open Command Prompt in that folder

### 3. Install Dependencies

Open **Command Prompt as Administrator**:
1. Right-click on "Command Prompt" or "PowerShell"
2. Select "Run as administrator"
3. Navigate to the Keyboard_merger folder:
   ```
   cd C:\path\to\Keyboard_merger
   ```
4. Install required packages:
   ```
   pip install -r requirements.txt
   ```

### 4. Verify Installation

Test that everything is installed correctly:
```bash
python keyboard_merger.py --help
```

You should see help information if everything is set up correctly.

## Quick Start

### Using the GUI (Easiest)

1. Open **Command Prompt as Administrator**
2. Navigate to the Keyboard_merger folder
3. Run:
   ```
   python keyboard_merger_gui.py
   ```
4. Follow the on-screen instructions

### Using Command Line

1. **Detect your devices:**
   ```
   python keyboard_merger.py detect
   ```
   Press keys on both devices, then Ctrl+C when done

2. **Configure devices** (replace with your device names):
   ```
   python keyboard_merger.py config "Device1" "Device2"
   ```

3. **Start merging:**
   ```
   python keyboard_merger.py start
   ```

## Creating a Shortcut

To make it easier to start, create a shortcut:

### For GUI:

1. Right-click on desktop → New → Shortcut
2. Location: `C:\Windows\System32\cmd.exe /c "cd C:\path\to\Keyboard_merger && python keyboard_merger_gui.py"`
3. Name it "Keyboard Merger"
4. Right-click the shortcut → Properties → Advanced
5. Check "Run as administrator"

### For Auto-Start:

1. Press `Win + R`
2. Type `shell:startup` and press Enter
3. Create a shortcut in this folder
4. The app will start when Windows boots

## Troubleshooting Installation

### Issue: "python is not recognized"

**Solution:**
- Reinstall Python and make sure to check "Add Python to PATH"
- Or add Python manually to PATH:
  1. Search for "Environment Variables" in Windows
  2. Edit System PATH
  3. Add Python installation directory (e.g., `C:\Python39`)

### Issue: "pip is not recognized"

**Solution:**
```bash
python -m pip install -r requirements.txt
```

### Issue: "Access is denied"

**Solution:**
- Make sure you're running Command Prompt as Administrator
- Right-click → "Run as administrator"

### Issue: "No module named 'keyboard'"

**Solution:**
```bash
pip install keyboard pynput pywin32
```

### Issue: "ImportError: DLL load failed"

**Solution:**
Install Visual C++ Redistributable:
- Download from [Microsoft](https://support.microsoft.com/en-us/help/2977003/the-latest-supported-visual-c-downloads)
- Install and restart your computer

## Uninstallation

To uninstall:

1. Delete the Keyboard_merger folder
2. (Optional) Remove Python packages:
   ```bash
   pip uninstall keyboard pynput pywin32
   ```

## Getting Help

If you encounter issues:

1. Check the [Troubleshooting](README.md#troubleshooting) section in README.md
2. Open an issue on GitHub
3. Make sure you have the latest version

## System Requirements

**Minimum:**
- Windows 10 (64-bit)
- 2 GB RAM
- Python 3.7+

**Recommended:**
- Windows 11 (64-bit)
- 4 GB RAM
- Python 3.9+
- SSD for faster loading
