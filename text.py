import pyautogui
import time

text = "Yahan jo text type karna hai woh likho"

print("5 second me typing start hogi...")
time.sleep(5)  # Cursor jahan rakhna hai wahan rakh do

pyautogui.write(text, interval=0.001)  # Bahut fast typing
