import time
import threading
from pynput.mouse import Button, Controller as MouseController
from pynput.keyboard import Listener, KeyCode

# Горячие клавиши для запуска/остановки и выхода
TOGGLE_KEY = KeyCode(char='s')
EXIT_KEY = KeyCode(char='q')

# Переменные для управления потоком
clicking = False
mouse = MouseController()

def clicker():
    """Поток, выполняющий клики."""
    while True:
        if clicking:
            mouse.click(Button.left, 1)
        time.sleep(0.001)  # Интервал между кликами

def toggle_event(key):
    """Обработчик нажатий клавиш."""
    global clicking
    if key == TOGGLE_KEY:
        clicking = not clicking
        if clicking:
            print("Автокликер запущен")
        else:
            print("Автокликер остановлен")
    elif key == EXIT_KEY:
        print("Выход из программы")
        return False  # Остановка слушателя клавиатуры

# Запуск потока для кликов
click_thread = threading.Thread(target=clicker)
click_thread.daemon = True  # Позволяет основному потоку завершиться, даже если этот поток еще работает
click_thread.start()

print("Нажмите 's' для запуска/остановки автокликера. Нажмите 'q' для выхода.")

# Запуск слушателя клавиатуры
with Listener(on_press=toggle_event) as listener:
    listener.join()