import requests
import tkinter as tk

def check_urls(url):
    try:
        response = requests.get(url, allow_redirects=True, timeout=10)
        status_code = response.status_code
        if status_code == 200:
            status = "Доступен"
        elif status_code == 403:
            status = "Вход запрещен"
        elif status_code == 404:
            status = "Не найдено"
        elif status_code >= 500:
            status = "Ошибка сервера"
        else:
            status = "Неизвестный статус"
        return f"{url} - {status} - {status_code}"
    except requests.exceptions.RequestException as e:
        return f"{url} - Ошибка подключения - {str(e)}"

def start_check():
    output_area.delete("1.0", tk.END)
    urls = url_entry.get("1.0", tk.END).strip().split("\n")
    for url in urls:
        if url.strip():
            result = check_urls(url.strip())
            output_area.insert(tk.END, result + '\n')

root = tk.Tk()
root.title("Проверка доступности сайтов")
root.geometry("600x400")
input_frame = tk.Frame(root)
input_frame.pack(pady=5, fill=tk.X)
url_entry_label = tk.Label(input_frame, text="Введите URL по одному в строке: ")
url_entry_label.pack(side=tk.LEFT)
url_entry = tk.Text(input_frame, height=3, width=40)
url_entry.pack(side=tk.LEFT, padx=5)
check_button = tk.Button(input_frame, text="Проверить", command=start_check)
check_button.pack(side=tk.LEFT)
output_frame = tk.Frame(root)
output_frame.pack(pady=5, fill=tk.BOTH, expand=True)
output_area = tk.Text(output_frame, wrap=tk.WORD, state='normal')
output_area.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

scrollbar = tk.Scrollbar(output_frame, command=output_area.yview)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
output_area.config(yscrollcommand=scrollbar.set)
root.mainloop()