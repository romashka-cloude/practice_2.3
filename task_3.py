import requests
import json
import tkinter as tk
from tkinter import ttk

URL = "https://www.cbr-xml-daily.ru/daily_json.js"
SAVE_FILE = "resource/save.json"

class CurrencyMonitor:
    def __init__(self):
        self.rates = self.load_rates()
        self.groups = self.load_groups()

    def load_rates(self):
        try:
            response = requests.get(URL)
            response.raise_for_status()  
            data = response.json()
            return data['Valute']
        except requests.RequestException as e:
            print(f"Ошибка загрузки курсов: {e}")
            return {}

    def load_groups(self):
        try:
            with open(SAVE_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return {}

    def save_groups(self):
        with open(SAVE_FILE, 'w', encoding='utf-8') as f:
            json.dump(self.groups, f, ensure_ascii=False, indent=2)

class CurrencyApp():
    def __init__(self, root):
        self.monitor = CurrencyMonitor()
        self.root = root
        self.root.title("Мониторинг курсов валют")

        self.create_widgets()

    def create_widgets(self):
        self.btn_show_all = ttk.Button(self.root, text='Показать все курсы валюты', command=self.show_all_rates)
        self.btn_show_all.pack(pady=10)

        self.entry_code = ttk.Entry(self.root)
        self.entry_code.pack(pady=10)
        self.entry_code.insert(0, "Введите код валюты")
        self.btn_show_by_code = ttk.Button(self.root, text='Показать курс валюты по коду', command=self.show_rate_by_code)
        self.btn_show_by_code.pack(pady=10)

        self.entry_group_names = ttk.Entry(self.root)  # Исправлено имя переменной
        self.entry_group_names.pack(pady=10)
        self.entry_group_names.insert(0, "Введите имя группы")

        self.btn_create_group = ttk.Button(self.root, text='Создать группу валют', command=self.create_group)
        self.btn_create_group.pack(pady=10)

        self.btn_show_group = ttk.Button(self.root, text="Показать все группы", command=self.show_group)
        self.btn_show_group.pack(pady=10)

        self.entry_add_currency = ttk.Entry(self.root)
        self.entry_add_currency.pack(pady=10)
        self.entry_add_currency.insert(0, "Введите код валюты добавления")

        self.btn_add_currency = ttk.Button(self.root, text="Добавить валюту в группу", command=self.add_currency_to_group)
        self.btn_add_currency.pack(pady=10)

        self.entry_remove_currency = ttk.Entry(self.root)
        self.entry_remove_currency.pack(pady=10)
        self.entry_remove_currency.insert(0, "Введите код валюты для удаления")

        self.btn_remove_currency = ttk.Button(self.root, text="Удалить валюту из группы", command=self.remove_currency_from_group)
        self.btn_remove_currency.pack(pady=10)

    def show_all_rates(self):
        rates_items = self.monitor.rates.items()
        rates_list = []
        for code, info in rates_items:
            rate_string = f"{code}: {info['Name']} - {info['Value']} руб."
            rates_list.append(rate_string)
        rates_info = "\n".join(rates_list)
        self.display_message("Все курсы валют", rates_info or "Нет доступных курсов")

    def show_rate_by_code(self):
        code = self.entry_code.get().upper()
        if code in self.monitor.rates:
            info = self.monitor.rates[code]
            self.display_message("Курс валюты", f"{code}: {info['Name']} - {info['Value']} руб.")
        else:
            self.display_message("Ошибка.", f"Валюта с кодом {code} не найдена.")

    def create_group(self):
        group_name = self.entry_group_names.get()  # Исправлено имя переменной
        if group_name:
            if group_name in self.monitor.groups:
                self.display_message("Ошибка.", "Группа с таким именем уже существует.")
            else:
                self.monitor.groups[group_name] = []
                self.monitor.save_groups()
                self.display_message("Успех", f"Группа {group_name} создана.")

    def show_group(self):
        groups_info = "\n".join(
            [f"{name}: {', '.join(codes) if codes else 'пустая'}" for name, codes in self.monitor.groups.items()])
        self.display_message("Все группы", groups_info or "Нет доступных групп.")

    def add_currency_to_group(self):
        group_name = self.entry_group_names.get()
        currency_code = self.entry_add_currency.get().upper()

        if group_name in self.monitor.groups and currency_code in self.monitor.rates:
            if currency_code not in self.monitor.groups[group_name]:
                self.monitor.groups[group_name].append(currency_code)
                self.monitor.save_groups()
                self.display_message("Успех", f"Валюта {currency_code} добавлена в группу {group_name}.")
            else:
                self.display_message("Ошибка.", f"Валюта {currency_code} уже присутствует в группе {group_name}.")
        else:
            self.display_message("Ошибка.", "Группа не найдена или валюта не существует.")

    def remove_currency_from_group(self):
        group_name = self.entry_group_names.get()
        currency_code = self.entry_remove_currency.get().upper()

        if group_name in self.monitor.groups:
            if currency_code in self.monitor.groups[group_name]:
                self.monitor.groups[group_name].remove(currency_code)
                self.monitor.save_groups()
                self.display_message("Успех", f"Валюта {currency_code} удалена из группы {group_name}.")
            else:
                self.display_message("Ошибка.", f"Валюта {currency_code} не найдена в группе {group_name}.")
        else:
            self.display_message("Ошибка.", "Группа не найдена.")

    def display_message(self, title, message):
        message_window = tk.Toplevel(self.root)
        message_window.title(title)

        msg_label = tk.Label(message_window, text=message)
        msg_label.pack(padx=20, pady=20)

if __name__ == "__main__":
    root = tk.Tk()
    app = CurrencyApp(root)
    root.mainloop()
