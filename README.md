[🇨🇳 中文](README_ZH.md) | [🇬🇧 English](README.md)

# Windows Window Toggler

A lightning-fast, zero-dependency Python script that toggles the visibility (hide/restore) of a specific Windows application. 

Designed as a **generic CLI tool**, it accepts the target window title as a parameter. This allows you to use the same script to control multiple different applications by simply passing different arguments in your launcher. It executes once and exits instantly, keeping your system resources completely free.

## Features
* **Generic Tool:** Pass any window title as an argument; no need to modify the Python code.
* **Zero Dependencies:** Relies entirely on built-in `ctypes` and native Windows API (`user32.dll`). No `pip install` required.
* **Instant Execution:** Runs and terminates in milliseconds. No background processes left behind.
* **Smart Restore:** Uses `SW_RESTORE` to ensure minimized windows return to their original size and position, and automatically brings them to the foreground for immediate interaction.

## Usage

Bind the script to a global hotkey using your preferred launcher (like Listary, Quicker, or AutoHotkey) and pass the window title as an argument.

### Example: Integration with Listary
1. Open Listary Options -> **Actions** (or Custom Commands).
2. Create a new command.
3. Set **Path** to your Python executable (use `pythonw.exe` to run silently without flashing a command prompt).
4. Set **Parameters** to the absolute path of this script followed by the target window title in quotes. 
   * *Example Format:* `"<Path to script>" "<Window Title>"`
   * *Real Example:* `"C:\Scripts\toggle_window.py" "Todo清单"`
5. Assign a hotkey and save.

*(You can repeat the above steps to create multiple hotkeys for different apps, simply by changing the `"Window Title"` parameter!)*

## How It Works
The script utilizes `FindWindowW` to locate the target window. If multiple windows share the exact same title, it naturally targets the one with the highest **Z-Order** (usually the most recently interacted with or "top-most" window). 

## License
MIT License