import pyautogui
import time 

pyautogui.scroll(10000) # rola a tela ate o maximo do inicio. negativo desce, positivo sobe

# captura onde o mouse estava a 5 segundos
time.sleep(5)
print(pyautogui.position())