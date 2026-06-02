import customtkinter as ctk
import psutil
import threading
import time
from datetime import datetime

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class FocusApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Focus Mode")
        self.geometry("400x300")
        self.is_running = False
        self.blacklist = ["steam.exe", "Discord.exe", "Telegram.exe", "cs2.exe", "Deadlock.exe"]

        self.label = ctk.CTkLabel(self, text="Установи дедлайн (ЧЧ:ММ)", font=("Arial", 20))
        self.label.pack(pady=20)

        self.time_entry = ctk.CTkEntry(self, placeholder_text="19:00", width=120)
        self.time_entry.pack(pady=10)

        self.btn = ctk.CTkButton(self, text="Запустить блокировку", command=self.toggle_focus)
        self.btn.pack(pady=20)

        self.status_label = ctk.CTkLabel(self, text="Статус: Ожидание", text_color="gray")
        self.status_label.pack(pady=10)

    def toggle_focus(self):
        if not self.is_running:
            try:
                t_str = self.time_entry.get()
                h, m = map(int, t_str.split(":"))
                self.target_time = datetime.now().replace(hour=h, minute=m, second=0, microsecond=0)
                
                if self.target_time < datetime.now():
                    self.status_label.configure(text="Ошибка: время в прошлом", text_color="red")
                    return

                self.is_running = True
                self.btn.configure(text="Остановить", fg_color="red")
                self.status_label.configure(text="Статус: Работает", text_color="green")
                
                threading.Thread(target=self.monitor_loop, daemon=True).start()
            except:
                self.status_label.configure(text="Ошибка формата (19:00)", text_color="red")
        else:
            self.is_running = False
            self.btn.configure(text="Запустить блокировку", fg_color=["#3B8ED0", "#1F6AA5"])
            self.status_label.configure(text="Статус: Остановлено", text_color="gray")

    def monitor_loop(self):
        while self.is_running:
            if datetime.now() >= self.target_time:
                self.is_running = False
                self.after(0, lambda: self.status_label.configure(text="Дедлайн достигнут!", text_color="yellow"))
                self.after(0, lambda: self.btn.configure(text="Запустить блокировку", fg_color="blue"))
                break
            
            for proc in psutil.process_iter(['name']):
                if proc.info['name'] in self.blacklist:
                    try:
                        proc.kill()
                    except:
                        pass
            time.sleep(5)

if __name__ == "__main__":
    app = FocusApp()
    app.mainloop()