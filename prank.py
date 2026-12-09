import os 
import random 
import threading 
import time 
import tkinter as tk  
from pathlib import Path  
import vlc  
from pynput import keyboard  

# ВНИМАНИЕ: ЗАМЕНИТЕ ПУТИ НА АКТУАЛЬНЫЕ ПУТИ К ВАШИМ ФАЙЛАМ!
# Файлы video.mp4 и sound.mp3 должны лежать по указанным путям
VIDEO_PATH = Path(r"C:\Users\true\Downloads\45896 (1).mp4") 
SOUND_PATH = Path(r"C:\Users\true\Downloads\❌😈for real guys😈❌-🥰ВКЛЮЧИ МУЗЫКУ🥰-kissvk.com.mp3")   

# Настройки интервалов (в секундах) 
WORK_DURATION = 10  # Длительность показа видео и блокировки 
MIN_WAIT = 30       # Минимальная пауза между срабатываниями 
MAX_WAIT = 60       # Максимальная пауза между срабатываниями     

def show_video(duration=10, block_keyboard=True): 
    # Проверка наличия видеофайла перед запуском 
    if not VIDEO_PATH.exists(): 
        print(f"Ошибка: видеофайл не найден по пути {VIDEO_PATH}") 
        return   
  
    # Инициализация движка VLC 
    instance = vlc.Instance("--no-video-title-show")   
  
    # Настройка отдельного плеера для звукового эффекта 
    sound_player = None 
    if SOUND_PATH.exists(): 
        sound_player = instance.media_player_new() 
        sound_media = instance.media_new(str(SOUND_PATH)) 
        sound_player.set_media(sound_media) 
    else: 
        print(f"Предупреждение: звук не найден по пути {SOUND_PATH}")   
  
    # Функция перезапуска звукового эффекта 
    def play_sound(): 
        if sound_player: 
            sound_player.stop() 
            sound_player.play()   
  
    # Обработчик нажатия любой клавиши 
    def on_press(key): 
        threading.Thread(target=play_sound, daemon=True).start()   
  
    # Запуск перехватчика клавиатуры с подавлением ввода 
    listener = None 
    if block_keyboard: 
        listener = keyboard.Listener(on_press=on_press, suppress=True) 
        listener.start() 
        print(f"Клавиатура заблокирована на {duration} секунд.")   
  
    # Создание полноэкранного окна поверх всех окон 
    root = tk.Tk() 
    root.attributes("-fullscreen", True)  
    root.attributes("-topmost", True)     
    root.configure(bg="black")            
    root.config(cursor="none")            
  
    # Создание контейнера для вывода видео 
    frame = tk.Frame(root, bg="black") 
    frame.pack(fill="both", expand=True) 
    root.update_idletasks()   
  
    # Настройка плеера для основного видеоролика 
    player = instance.media_player_new() 
    media = instance.media_new(str(VIDEO_PATH)) 
    player.set_media(media)   
  
    # Встраивание видеопотока VLC в окно Tkinter 
    if os.name == "nt": 
        player.set_hwnd(frame.winfo_id())     
    else: 
        player.set_xwindow(frame.winfo_id())  
  
    # Функция корректного закрытия окна 
    def close(): 
        root.quit() 
        root.destroy()   
  
    # Запуск видео и установка таймера на закрытие окна 
    player.play() 
    root.after(duration * 1000, close)   
  
    try: 
        root.mainloop() 
    finally: 
        # Гарантированное освобождение ресурсов 
        player.stop() 
        player.release() 
        if sound_player: 
            sound_player.stop() 
            sound_player.release()           
        instance.release() 
        if listener: 
            listener.stop() 
            print("Клавиатура разблокирована.")     

if __name__ == "__main__":   
    print("Фоновый режим запущен. Для остановки закройте консоль или нажмите Ctrl + C.")   
    try:   
        while True: 
            wait_time = random.uniform(MIN_WAIT, MAX_WAIT)   
            print(f"Следующее срабатывание через {wait_time:.1f} сек...")   
            time.sleep(wait_time)   
            show_video(duration=WORK_DURATION, block_keyboard=True)     
    except KeyboardInterrupt:   
        print("\nПрограмма остановлена пользователем.")