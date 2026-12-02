import time
import keyboard

# State variable to track whether the auto-presser is active
running = False

def toggle_macro():
    global running
    running = not running
    if running:
        print("[+] Macro ACTIVATED (Alternating F and E every 1 second). Press 'P' again to stop.")
    else:
        print("[-] Macro PAUSED.")

# Register 'p' as the toggle hotkey
keyboard.add_hotkey('p', toggle_macro)

print("=== Moon Sweepers Auto-Presser (Alternating) ===")
print("Press 'P' anywhere to start/stop alternating F and E.")
print("Press Ctrl+C in this terminal to exit the script completely.\n")

try:
    while True:
        if running:
# Press F and wait 1 second
            keyboard.send('f')
            time.sleep(0.1)

# Check if paused during the sleep so it stops right away
        if not running:
            continue

# Press E and wait 1 second
        keyboard.send('e')
        time.sleep(0.3)
    else:
# Small sleep to prevent high CPU usage while idle
        time.sleep(0.1)
except KeyboardInterrupt:
    print("\nExiting script.")