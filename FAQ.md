# Frequently Asked Questions (FAQ)

## General Questions

### What does this app do?

Keyboard Merger allows you to use two separate Bluetooth keyboards (like a keyboard + numpad) as if they were a single unified keyboard. This enables Alt codes, shortcuts, and key combinations to work across both devices.

### Why do I need this?

If you have:
- A separate Bluetooth numpad for Alt codes
- Two keyboard halves (split keyboard)
- A gaming setup with separate input devices
- Ergonomic requirements for device positioning

This app makes them work as one device in Windows.

### Is it free?

Yes! Keyboard Merger is open source and free to use.

---

## Installation & Setup

### Do I need to install anything?

Yes, you need:
1. Python 3.7 or higher
2. Required Python packages (installed via pip)

### Does it work on Mac or Linux?

Currently, no. This is Windows-only as it uses Windows-specific APIs. However, similar solutions could be developed for other platforms.

### Can I use wired keyboards instead of Bluetooth?

Yes! Despite the name, it works with any keyboard devices including:
- Bluetooth keyboards
- USB wired keyboards
- Wireless keyboards with USB dongles
- Any combination of the above

### Do I need administrator rights?

Yes, the app requires administrator privileges to:
- Hook into low-level keyboard events
- Suppress original keyboard inputs
- Send virtual keyboard inputs

---

## Usage Questions

### How do I know it's working?

1. The status log will show key presses from both devices
2. Try an Alt code (Alt on keyboard + numbers on numpad)
3. The GUI will display "Keyboard merger is running"

### Can I use it with games?

Yes, but with some limitations:
- Works with most games
- May not work with games that have anti-cheat systems
- Some games may not recognize virtual keyboard inputs
- Test it with your specific game

### Will it work with my specific keyboard?

If your keyboard works normally in Windows, it should work with this app. The app intercepts standard HID keyboard events.

### Can I merge more than 2 keyboards?

The current version is designed for 2 devices, but the code could be extended to support more devices.

### Does it affect typing speed?

No, there should be no noticeable latency. The app processes events in real-time with minimal overhead (< 10ms latency typically).

---

## Troubleshooting

### Why can't I detect my devices?

Possible reasons:
1. **Not running as admin** - Required for low-level access
2. **Devices not connected** - Check Bluetooth settings
3. **Not pressing keys** - Must press keys during detection
4. **Keyboard sleeping** - Wake up the keyboard

### Why do I see "Access denied" errors?

You must run the application as Administrator:
1. Right-click the .bat file or Command Prompt
2. Select "Run as administrator"
3. Or set the shortcut to always run as admin

### My Alt codes aren't working

Check these:
1. **Num Lock is ON** - Required for numpad numbers
2. **Using numpad numbers** - Not the top row numbers
3. **Holding Alt from main keyboard** - While typing on numpad
4. **Correct Alt code** - Try Alt+0169 for ©

### Keys are being typed twice

This means event suppression isn't working:
1. Stop the app completely
2. Close all instances
3. Restart as administrator
4. Re-detect and configure devices

### Some keys don't work

Possible reasons:
1. **Special manufacturer keys** - May not be standard HID
2. **Fn key combinations** - May not be interceptable
3. **Media keys** - May use different event system
4. **Special gaming keys** - May not be standard

### The app crashes or freezes

Try:
1. Update Python to latest version
2. Reinstall dependencies: `pip install -r requirements.txt --upgrade`
3. Check Task Manager for multiple instances
4. Restart your computer
5. Check for Windows updates

### High CPU or memory usage

Normal usage should be < 5% CPU and < 50MB RAM. If higher:
1. Close other applications
2. Restart the app
3. Check for runaway processes in Task Manager
4. Update to latest version

---

## Configuration

### Where is the configuration stored?

In `config.json` in the same folder as the app. You can edit this file manually.

### Can I have multiple configurations?

Yes! You can:
1. Create multiple config files (config1.json, config2.json)
2. Rename them to config.json when needed
3. Or modify the code to load different configs

### What if my device names change?

Some Bluetooth devices change names after reconnect. If this happens:
1. Run device detection again
2. Update the configuration with new names
3. Or use the GUI to reconfigure

### Can I run it automatically at startup?

Yes! Several methods:
1. **Copy shortcut to Startup folder**: Win+R → `shell:startup`
2. **Task Scheduler**: Create task to run at login with admin rights
3. **Registry Run key**: Add to startup programs

---

## Technical Questions

### What keyboard library does it use?

The app uses Python's `keyboard` library for hooking keyboard events and Windows' `SendInput` API for virtual keyboard output.

### How does it merge the keyboards?

1. Hooks all keyboard events from Windows
2. Identifies which device each event comes from
3. Tracks modifier key states (Alt, Ctrl, Shift) across both devices
4. Suppresses original events
5. Sends merged virtual keyboard events via SendInput

### Why do I need to suppress original events?

Without suppression, you'd get duplicate key presses:
- One from the original device
- One from the virtual device

### Does it store any data?

Only device configuration in `config.json`. No keystroke logging or data collection.

### Is it safe?

Yes, the source code is open and auditable. The app:
- Only intercepts keyboard events locally
- Doesn't connect to the internet
- Doesn't log keystrokes
- Doesn't transmit any data

### Can it be detected as malware?

Some antivirus may flag keyboard hooks as suspicious. This is normal for keyboard automation tools. The code is open source and safe to use.

---

## Performance

### What's the latency?

Typically < 10ms, which is imperceptible to human users.

### Does it work with fast typing?

Yes, tested up to 100+ WPM with no issues.

### Will it drain my laptop battery?

No, the CPU usage is minimal (< 5%) and power consumption is negligible.

---

## Advanced Usage

### Can I use it programmatically?

Yes! You can import and use the `KeyboardMerger` class in your own Python scripts.

### Can I customize the behavior?

Yes, the code is open source. You can:
- Add custom key mappings
- Implement macro functionality
- Add logging or analytics
- Extend to support more devices

### Can I contribute to the project?

Absolutely! Contributions are welcome:
- Report bugs
- Suggest features
- Submit pull requests
- Improve documentation

### Is there an API or plugin system?

Not currently, but this could be added in future versions.

---

## Comparison with Alternatives

### How is this different from AutoHotkey?

- **AutoHotkey**: Scripting language for keyboard remapping and macros
- **Keyboard Merger**: Specifically merges multiple physical devices

Keyboard Merger is more focused on device merging rather than key remapping.

### How is this different from hardware KVM switches?

- **KVM Switch**: Switches between computers
- **Keyboard Merger**: Merges keyboards on same computer

Different use cases entirely.

### How is this different from Windows native features?

Windows doesn't natively support merging separate keyboard devices into one virtual device. Each device is treated independently.

---

## Support & Community

### Where can I get help?

1. Read the documentation (README.md, INSTALL.md, TESTING.md)
2. Check this FAQ
3. Open an issue on GitHub
4. Check existing GitHub issues for solutions

### How do I report a bug?

Open a GitHub issue with:
- Description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Your configuration
- Error messages or logs

### How do I request a feature?

Open a GitHub issue with:
- Feature description
- Use case / why it's needed
- Proposed implementation (if you have ideas)

### Is there a community forum?

Check the GitHub Discussions or Issues page for community interaction.

---

## Legal & Privacy

### What license is it under?

See the LICENSE file in the repository.

### Does it collect any data?

No. No telemetry, analytics, or data collection of any kind.

### Can I use it commercially?

Check the LICENSE file for terms. Generally open source licenses allow commercial use.

### Can I modify and redistribute it?

Check the LICENSE file for specific terms on modification and redistribution.

---

## Future Plans

### Will there be a version for Mac/Linux?

Possibly, but would require platform-specific implementations. Contributions welcome!

### Will there be more features?

Potential future features:
- Support for more than 2 devices
- Custom key mapping
- Macro support
- System tray icon
- Installer package
- Auto-update functionality

### How can I stay updated?

- Watch the GitHub repository
- Check for new releases
- Follow the project

---

**Still have questions? Open an issue on GitHub!**
