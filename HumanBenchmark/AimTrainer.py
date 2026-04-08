import pyautogui
import keyboard
import time
import win32api, win32con
import numpy as np

xTL, yTL = 1132, 312  # Top-left corner
xBR, yBR = 2375, 971  # Bottom-right corner

Width = xBR - xTL
Height = yBR - yTL

blue_r, blue_g, blue_b = 32, 108, 167  # Your background blue
blue_tolerance = 10
dark_threshold = 40

def click(x, y):
    win32api.SetCursorPos((x, y))
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0)
    time.sleep(0.01)
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0)

while not keyboard.is_pressed('q'):
    screenshot = pyautogui.screenshot(region=(xTL, yTL, Width, Height))
    img = np.array(screenshot)[:, :, :5]

    # Mask for "not blue"
    mask_blue = np.all(np.abs(img - [blue_r, blue_g, blue_b]) <= blue_tolerance, axis=-1)
    not_blue = ~mask_blue
    # Mask for "dark"
    dark = np.all(img < dark_threshold, axis=-1)
    # Final mask: not blue and dark
    mask = not_blue & dark

    if np.any(mask):
        y, x = np.argwhere(mask)[0]
        screen_x = xTL + x
        screen_y = yTL + y
        click(screen_x, screen_y)

    time.sleep(0.01)
