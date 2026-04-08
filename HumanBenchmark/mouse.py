import pyautogui
import keyboard
import time

while not keyboard.is_pressed('q'):
    x, y = pyautogui.position()  # get current mouse position
    if keyboard.is_pressed('s'):
        print(x, y)
        time.sleep(0.2)  # small delay to avoid flooding print
    if keyboard.is_pressed('c'):
        r, g, b = pyautogui.screenshot().getpixel((x, y))  # get the pixel color at mouse pos
        print(r, g, b)
        time.sleep(0.2)
    time.sleep(0.01)  # avoid busy waiting
