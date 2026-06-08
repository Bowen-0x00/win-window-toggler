[🇨🇳 中文](README_ZH.md) | [🇬🇧 English](README.md)

# Windows Window Toggler

A lightning-fast, zero-dependency Python script that toggles the visibility (hide/restore) of a specific Windows application. 

Instead of running a continuous background loop to listen for hotkeys, this script is designed to execute once and exit instantly. This makes it perfect for integrating with custom launcher tools like **Listary**, **Quicker**, or **AutoHotkey**, keeping your system resources completely free.

## Features
* **Zero Dependencies:** Relies entirely on built-in `ctypes` and native Windows API (`user32.dll`). No `pip install` required.
* **Instant Execution:** Runs and terminates in milliseconds. No background processes left behind.
* **Smart Restore:** Uses `SW_RESTORE` to ensure minimized windows return to their original size and position, and automatically brings them to the foreground for immediate interaction.

## Usage

This script is ready to use out of the box. Simply bind it to a global hotkey using your preferred launcher.

### Example: Integration with Listary
1. Open Listary Options -> **Actions** (or Custom Commands).
2. Create a new command.
3. Set **Path** to your Python executable (use `pythonw.exe` to run silently without flashing a command prompt window).
4. Set **Parameters** to the absolute path of this script (e.g., `"C:\Scripts\toggle_todo.py"`).
5. Assign a hotkey and you are good to go!

> **Note:** The script defaults to targeting the window titled `"Todo清单"`. If you are using a localized version of the app with a different title, or wish to use this tool for a completely different application, simply open the `.py` file and modify the `TARGET_TITLE` string.

## How It Works
The script utilizes `FindWindowW` to locate the target window. If multiple windows share the exact same title, it naturally targets the one with the highest **Z-Order** (usually the most recently interacted with or "top-most" window). 

## License
MIT License