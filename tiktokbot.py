import pyautogui
import time


a = False


while a:
    pyautogui.doubleClick(700, 400)
    time.sleep(1)
    pyautogui.press('down')
    time.sleep(20)
