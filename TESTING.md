# Testing Guide for Keyboard Merger

This guide will help you verify that the Keyboard Merger is working correctly.

## Pre-Test Checklist

- [ ] Both Bluetooth devices are connected and working
- [ ] Python and all dependencies are installed
- [ ] Application is running as Administrator
- [ ] Devices are detected and configured
- [ ] Keyboard Merger is started

## Basic Tests

### Test 1: Simple Key Presses

**What to test**: Basic keys from both devices

**Steps**:
1. Start the Keyboard Merger
2. Open Notepad or any text editor
3. Press keys on your main keyboard
4. Press keys on your numpad
5. Verify all keys appear in the text editor

**Expected result**: All keys from both devices work normally

---

### Test 2: Alt Codes

**What to test**: Alt key on one device + numbers on another

**Steps**:
1. Start the Keyboard Merger
2. Open Notepad or any text editor
3. Hold **Alt** key on your main keyboard
4. Type **0169** on your numpad
5. Release **Alt** key

**Expected result**: You should see the copyright symbol: ©

**More Alt codes to try**:
- Alt + 0174 = ® (Registered trademark)
- Alt + 0153 = ™ (Trademark)
- Alt + 0216 = Ø (O with slash)
- Alt + 0188 = ¼ (One quarter)
- Alt + 1 = ☺ (Smiley face)
- Alt + 3 = ♥ (Heart)

---

### Test 3: Ctrl Shortcuts

**What to test**: Ctrl key combinations

**Steps**:
1. Open Notepad and type some text
2. Hold **Ctrl** on main keyboard
3. Press **A** (select all)
4. Hold **Ctrl** on main keyboard
5. Press **C** (copy)
6. Hold **Ctrl** on main keyboard
7. Press **V** (paste)

**Expected result**: Text operations work correctly

---

### Test 4: Shift + Keys

**What to test**: Shift modifier for uppercase

**Steps**:
1. Open Notepad
2. Hold **Shift** on main keyboard
3. Type letters and numbers on numpad (if available)
4. Verify uppercase/symbols appear

**Expected result**: Shift modifier works across devices

---

### Test 5: Multiple Modifiers

**What to test**: Combinations like Ctrl+Shift+Key

**Steps**:
1. Open a browser
2. Hold **Ctrl** + **Shift** on main keyboard
3. Press **T** to reopen closed tab
4. Hold **Ctrl** + **Shift** on main keyboard
5. Press **N** to open incognito window

**Expected result**: Complex shortcuts work correctly

---

### Test 6: Windows Key Shortcuts

**What to test**: Windows key combinations

**Steps**:
1. Hold **Windows** key on main keyboard
2. Press numbers **1-9** on numpad
3. Should open/switch to taskbar applications

**More Windows shortcuts**:
- Win + E = File Explorer
- Win + D = Show Desktop
- Win + L = Lock Computer
- Win + R = Run dialog

**Expected result**: Windows shortcuts work correctly

---

## Advanced Tests

### Test 7: Gaming Test

**What to test**: Simultaneous key presses

**Steps**:
1. Open a game or typing test website
2. Use WASD on main keyboard
3. Simultaneously press numbers on numpad
4. Verify no keys are missed or doubled

**Expected result**: No lag or key drops

---

### Test 8: Rapid Key Presses

**What to test**: Fast typing

**Steps**:
1. Open a typing speed test website
2. Type as fast as possible using both devices
3. Check for missed or doubled keys

**Expected result**: All keys register correctly

---

### Test 9: Held Keys

**What to test**: Key repeat functionality

**Steps**:
1. Open Notepad
2. Hold down a key on main keyboard
3. Verify it repeats
4. Hold down a key on numpad
5. Verify it repeats

**Expected result**: Key repeat works on both devices

---

### Test 10: Special Keys

**What to test**: Function keys and special keys

**Test these if available**:
- F1-F12 function keys
- Page Up/Down
- Home/End
- Insert/Delete
- Print Screen
- Num Lock
- Caps Lock

**Expected result**: All special keys work correctly

---

## Troubleshooting Test Failures

### If Alt codes don't work:

1. Make sure you're using the numpad numbers (not top row)
2. Verify Num Lock is ON
3. Check that you're holding Alt from main keyboard
4. Try restarting the Keyboard Merger

### If keys are doubled:

1. Stop the Keyboard Merger
2. Restart it
3. Make sure only one instance is running
4. Check device configuration is correct

### If keys are missed:

1. Check system resource usage (CPU/RAM)
2. Close other applications
3. Verify both devices are properly connected
4. Check Bluetooth connection strength

### If specific keys don't work:

1. Test the keys without Keyboard Merger running
2. Some keys may not be supported by the keyboard library
3. Check if it's a special manufacturer key

---

## Performance Benchmark

**Expected Performance**:
- Key press latency: < 10ms
- CPU usage: < 5%
- RAM usage: < 50MB
- No dropped keys at normal typing speed (< 100 WPM)

**How to check**:
1. Open Task Manager
2. Find python.exe process
3. Monitor CPU and memory usage
4. Should be minimal even during active use

---

## Reporting Issues

If tests fail, please report with:

1. **Test number** that failed
2. **Expected result** vs **actual result**
3. **Device names** from config.json
4. **Windows version**
5. **Python version**
6. **Error messages** from the log

---

## Success Criteria

✅ All basic tests pass
✅ Alt codes work correctly
✅ No doubled or missed keys
✅ Low system resource usage
✅ No crashes or errors
✅ Smooth typing experience

---

## Additional Tips

- Test regularly after Windows updates
- Test with different applications (browsers, Office, games)
- Test after Bluetooth disconnects/reconnects
- Keep the application log for debugging
- Save your working configuration

**If all tests pass, your Keyboard Merger is working perfectly!** 🎉
