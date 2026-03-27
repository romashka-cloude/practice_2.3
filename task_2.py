import psutil
import tkinter as tk
from tkinter import ttk

def update_monitor():
    # Получение данных о CPU
    cpu_usage = psutil.cpu_percent(interval=1)
    cpu_label.config(text=f"Загрузка CPU: {cpu_usage}%")

    # Получение данных об ОЗУ
    memory= psutil.virtual_memory()
    memory_used = memory.used / (1024 ** 2)
    memory_total = memory.total / (1024 ** 2)
    memory_label.config(
        text=f"ОЗУ: {memory_used:.2f} МБ / {memory_total:.2f} МБ ({memory.percent}%)"
    )

    # Получение данных о диске
    disk = psutil.disk_usage('/')
    disk_used = disk.used / (1024 ** 3)
    disk_total = disk.total / (1024 ** 3)
    disk_label.config(text=f"Диск: {disk_used:.2f} ГБ / {disk_total:.2f} ГБ ({disk.percent}%)")

    root.after(2000, update_monitor)

root = tk.Tk()
root.title("Системный мониторинг")
root.geometry("300x300")
root.resizable(False, False)

cpu_label = ttk.Label(root, text="Загрузка CPU: 0%", font=("Times New Roman", 12))
cpu_label.pack(pady=5, anchor=tk.W)

memory_label = ttk.Label(root, text="ОЗУ: 0.00 МБ / 0.00 МБ (0%)", font=("Times New Roman", 12))
memory_label.pack(pady=5, anchor=tk.W)

disk_label = ttk.Label(root, text="Диск: 0.00 ГБ / 0.00 ГБ (0%)", font=("Times New Roman", 12))
disk_label.pack(pady=5, anchor=tk.W)

update_monitor()
root.mainloop()