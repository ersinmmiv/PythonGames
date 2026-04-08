from pyautogui import *
import pyautogui
import time
import keyboard
import random
import win32api, win32con

#pyautogui.displayMousePosition()

#1475 578 g=151 
x = 1475
y = 578

def click(x, y):
    win32api.SetCursorPos((x, y))
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTDOWN, 0, 0)
    time.sleep(0.01)
    win32api.mouse_event(win32con.MOUSEEVENTF_LEFTUP, 0, 0)
    
while not keyboard.is_pressed('q'):
    time.sleep(0.01)
    pixelColor = pyautogui.pixel(x, y)
    if pixelColor[1] == 151:
        click(x, y)

    if pixelColor[2] >= 151:
        click(x, y)
        time.sleep(1)
