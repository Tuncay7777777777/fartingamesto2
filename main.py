import tkinter as tk
from tkinter import messagebox
import random

class PhoneRepairEvolution:
    def __init__(self, root):
        self.root = root
        self.root.title("Phone Repair: Evolution Mode")
        self.root.geometry("850x700")
        self.root.configure(bg="#0a0a0a")

        # Ресурсы
        self.money = 200
        self.parts = 5
        self.repairs_count = 0  # Твой уровень (опыт)
        self.state = "WAITING"
        self.current_client = None
        self.current_task = ""
        self.typed_task = ""

        # База персонажей
        self.clients_database = [
            {"name": "Бабушка", "icon": "👵", "dialog": "Внучок, не могу найти 'Одноклассники'!"},
            {"name": "Бизнесмен", "icon": "👨‍💼", "dialog": "Телефон сел на самом важном звонке!"},
            {"name": "Студент", "icon": "👨‍🎓", "dialog": "Экран разбился, когда я бежал на пару..."},
            {"name": "Блогерша", "icon": "👩‍🎤", "dialog": "Как я буду делать селфи без камеры?!"},
            {"name": "Хакер", "icon": "👨‍💻", "dialog": "Нужно вскрыть этот девайс, только тихо."},
            {"name": "Строитель", "icon": "👷", "dialog": "Упал в бетономешалку. Посмотришь?"},
            {"name": "Космонавт", "icon": "👨‍🚀", "dialog": "В невесомости он ударился об иллюминатор."},
            {"name": "Повар", "icon": "👨‍🍳", "dialog": "Упал в кастрюлю с борщом. Сметану я вытер."},
            {"name": "Клоун", "icon": "🤡", "dialog": "Он запищал и лопнул! Починишь?"},
            {"name": "Врач", "icon": "👩‍⚕️", "dialog": "Срочно, я жду важный звонок из операционной!"},
            {"name": "Рокер", "icon": "🎸", "dialog": "Разбил его на концерте, было круто!"},
            {"name": "Полицейский", "icon": "👮", "dialog": "Это вещдок. Нам нужно его включить."}
        ]

        self.setup_ui()
        self.root.bind("<Key>", self.handle_keypress)

    def setup_ui(self):
        # Верхняя панель
        self.top_bar = tk.Frame(self.root, bg="#1a1a1a", height=70)
        self.top_bar.pack(fill="x")

        self.lbl_money = tk.Label(self.top_bar, text=f"💰 ${self.money}", fg="#00ff00", bg="#1a1a1a", font=("Courier", 18, "bold"))
        self.lbl_money.pack(side="left", padx=20)

        self.lbl_level = tk.Label(self.top_bar, text=f"📊 Уровень: {self.repairs_count}", fg="#ffcc00", bg="#1a1a1a", font=("Courier", 16))
        self.lbl_level.pack(side="left", padx=20)

        self.lbl_parts = tk.Label(self.top_bar, text=f"📦 Детали: {self.parts}", fg="#00ccff", bg="#1a1a1a", font=("Courier", 16))
        self.lbl_parts.pack(side="left", padx=20)

        # Сцена
        self.main_stage = tk.Frame(self.root, bg="#0a0a0a")
        self.main_stage.pack(expand=True, fill="both")

        self.phone_type_lbl = tk.Label(self.main_stage, text="МАСТЕРСКАЯ", fg="#555", bg="#0a0a0a", font=("Arial", 14, "italic"))
        self.phone_type_lbl.pack(pady=10)

        self.client_icon = tk.Label(self.main_stage, text="🏢", font=("Arial", 100), bg="#0a0a0a", fg="white")
        self.client_icon.pack(pady=20)

        self.display_text = tk.Label(self.main_stage, text="Добро пожаловать в сервис!", fg="#eee", bg="#0a0a0a", font=("Arial", 16), wraplength=600)
        self.display_text.pack(pady=10)

        self.task_label = tk.Label(self.main_stage, text="", fg="#ff3333", bg="#0a0a0a", font=("Consolas", 35, "bold"))
        self.task_label.pack(pady=20)

        # Кнопки
        self.btn_frame = tk.Frame(self.root, bg="#1a1a1a", height=100)
        self.btn_frame.pack(fill="x", side="bottom")

        self.action_btn = tk.Button(self.btn_frame, text="ПРИНЯТЬ КЛИЕНТА", command=self.next_event, bg="#333", fg="white", font=("Arial", 12), width=25, height=2)
        self.action_btn.pack(side="left", padx=40, pady=25)

        self.go_shop_btn = tk.Button(self.btn_frame, text="ПОЙТИ В МАГАЗИН", command=self.toggle_location, bg="#444", fg="white", font=("Arial", 12), width=25, height=2)
        self.go_shop_btn.pack(side="right", padx=40, pady=25)

    def next_event(self):
        if self.state == "WAITING":
            self.spawn_client()
        elif self.state == "DIALOG":
            self.start_repair()

    def spawn_client(self):
        if self.parts <= 0:
            messagebox.showwarning("Запчасти", "У вас нет запчастей! Идите в магазин.")
            return

        # Определяем тип телефона по уровню
        if self.repairs_count < 10:
            p_type = "Android (Обычный)"
        elif self.repairs_count < 20:
            p_type = "iPhone (Сложный)"
        else:
            p_type = "Nokia 3310 (ЛЕГЕНДА)"

        self.current_client = random.choice(self.clients_database)
        self.client_icon.config(text=self.current_client["icon"])
        self.display_text.config(text=f"{self.current_client['name']}: {self.current_client['dialog']}")
        self.phone_type_lbl.config(text=f"Устройство: {p_type}", fg="#00ff00")
        self.action_btn.config(text="НАЧАТЬ РЕМОНТ", bg="#27ae60")
        self.state = "DIALOG"

    def start_repair(self):
        self.state = "REPAIRING"
        self.action_btn.config(state="disabled", text="ЧИНЮ...")
        self.go_shop_btn.config(state="disabled")

        # Длина слова зависит от уровня
        if self.repairs_count < 10:
            length = random.randint(5, 7)
        elif self.repairs_count < 20:
            length = 9 # iPhone
        else:
            length = 12 # Nokia

        self.current_task = "".join(random.choices("ABCDEFGHJKLMNPQRSTUVWXYZ", k=length))
        self.typed_task = ""
        self.task_label.config(text=self.current_task, fg="#ffcc00")

    def handle_keypress(self, event):
        if self.state != "REPAIRING": return
        char = event.char.upper()
        if char == self.current_task[len(self.typed_task)]:
            self.typed_task += char
            self.task_label.config(text=self.current_task[len(self.typed_task):], fg="#00ff00")
            if self.typed_task == self.current_task:
                self.finish_repair()
        else:
            self.typed_task = ""
            self.task_label.config(text=self.current_task, fg="#ff3333")

    def finish_repair(self):
        self.repairs_count += 1
        pay = 50 + (self.repairs_count * 5) # Чем выше уровень, тем больше платят
        self.money += pay
        self.parts -= 1
        
        self.update_stats()
        self.state = "WAITING"
        self.task_label.config(text="")
        self.action_btn.config(state="normal", text="СЛЕДУЮЩИЙ", bg="#333")
        self.go_shop_btn.config(state="normal")
        
        # Проверка события
        if random.random() < 0.2:
            self.check_random_event()
        else:
            self.display_text.config(text=f"Готово! Получено ${pay}. Теперь у вас {self.repairs_count} опыта.")

    def check_random_event(self):
        events = [
            ("Налоги", -40, "Налоговая проверила вашу лавку. Штраф: -$40"),
            ("Чаевые", 60, "Клиент так рад, что оставил чаевые: +$60"),
            ("Кража", -2, "Кто-то украл детали со склада! -2 запчасти")
        ]
        ev_name, val, msg = random.choice(events)
        if ev_name == "Кража":
            self.parts = max(0, self.parts + val)
        else:
            self.money += val
        
        self.update_stats()
        messagebox.showinfo("СОБЫТИЕ!", msg)

    def toggle_location(self):
        if self.go_shop_btn.cget("text") == "ПОЙТИ В МАГАЗИН":
            self.client_icon.config(text="🏪")
            self.display_text.config(text="МАГАЗИН: Детали стоят $50 за коробку.")
            self.action_btn.config(text="КУПИТЬ ДЕТАЛЬ ($50)", command=self.buy_part, bg="#d35400")
            self.go_shop_btn.config(text="ВЕРНУТЬСЯ В ЛАВКУ")
        else:
            self.client_icon.config(text="🏢")
            self.display_text.config(text="Вы вернулись. Ждем клиентов.")
            self.action_btn.config(text="ПРИНЯТЬ КЛИЕНТА", command=self.next_event, bg="#333")
            self.go_shop_btn.config(text="ПОЙТИ В МАГАЗИН")
            self.state = "WAITING"

    def buy_part(self):
        if self.money >= 50:
            self.money -= 50
            self.parts += 1
            self.update_stats()
        else:
            messagebox.showerror("Деньги", "Недостаточно денег!")

    def update_stats(self):
        self.lbl_money.config(text=f"💰 ${self.money}")
        self.lbl_level.config(text=f"📊 Уровень: {self.repairs_count}")
        self.lbl_parts.config(text=f"📦 Детали: {self.parts}")

if __name__ == "__main__":
    root = tk.Tk()
    game = PhoneRepairEvolution(root)
    root.mainloop()