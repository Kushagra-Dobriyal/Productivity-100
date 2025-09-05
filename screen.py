import pyautogui
import time

while True:
    # Take screenshot
    screenshot = pyautogui.screenshot()

    # Save with sequential file name
    filename = f"screenshot_1.png"
    screenshot.save(filename)
    print(f"Saved {filename}")


    # Wait for 20 seconds before next capture
    time.sleep(5)
