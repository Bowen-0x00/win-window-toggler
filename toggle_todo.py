import ctypes
import sys

# --- Windows API Constants ---
SW_HIDE = 0
SW_RESTORE = 9

def toggle_window_visibility(window_title):
    # Load user32.dll
    user32 = ctypes.windll.user32
    
    # Find the top-level window handle (HWND) by exact title match.
    # The first parameter 'None' skips class name filtering.
    # It returns the first matched window in the current Z-Order.
    hwnd = user32.FindWindowW(None, window_title)
    
    if not hwnd:
        print(f"Window with title '{window_title}' not found. Exiting.")
        sys.exit(1)
        
    # Check current visibility status of the window
    is_visible = user32.IsWindowVisible(hwnd)
    
    if is_visible:
        # If visible, hide the window
        user32.ShowWindow(hwnd, SW_HIDE)
    else:
        # If hidden or minimized, restore its size/position and bring it to the front
        user32.ShowWindow(hwnd, SW_RESTORE)
        user32.SetForegroundWindow(hwnd)

if __name__ == "__main__":
    # Check if a window title was passed as a command-line argument
    if len(sys.argv) < 2:
        print("Usage: pythonw toggle_window.py \"<Window Title>\"")
        sys.exit(1)
        
    # Join all arguments in case the title contains unquoted spaces
    target_title = " ".join(sys.argv[1:])
    
    toggle_window_visibility(target_title)