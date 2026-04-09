import pyautogui
import time

try:
    while True:
        x, y = pyautogui.position()
        print(f"Posição do cursor: X={x}, Y={y}", end="\r")
        time.sleep(0.1)
except KeyboardInterrupt:
    print("\nPrograma encerrado.")
