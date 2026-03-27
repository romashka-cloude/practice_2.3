import requests
import tkinter as tk
import tkinter.ttk as ttk

GITHUB_API_URL = 'https://api.github.com'

def get_user_profile(username):
    url = f"{GITHUB_API_URL}/users/{username}"
    response = requests.get(url)
    if response.status_code == 200:
        user_data = response.json()
        return f"""
{'=' * 50}
ПРОФИЛЬ ПОЛЬЗОВАТЕЛЯ: {username}
{'=' * 50}
Имя: {user_data.get('name', 'Не указано')}
Ссылка на профиль: {user_data.get('html_url', 'Не указано')}
Количество репозиториев: {user_data.get('public_repos', 0)}
Количество обсуждений: {user_data.get('public_gists', 0)}
Количество подписок: {user_data.get('following', 0)}
Количество подписчиков: {user_data.get('followers', 0)}
{'=' * 50}
"""
    else:
        return f"Ошибка {response.status_code}: {response.json().get('message', 'Неизвестная ошибка')}"

def get_user_repositories(username):
    url = f"{GITHUB_API_URL}/users/{username}/repos"
    response = requests.get(url)
    if response.status_code == 200:
        repos_data = response.json()
        if not repos_data:
            return f"У пользователя {username} нет публичных репозиториев."
        result = f"\\n{'=' * 60}\\n"
        result += f"РЕПОЗИТОРИИ ПОЛЬЗОВАТЕЛЯ: {username}\\n"
        result += f"{'=' * 60}\\n"
        result += f"Всего: {len(repos_data)} репозиториев\\n"
        result += f"{'=' * 60}\\n\\n"
        i = 1
        for repo in repos_data:
            result += f"{i}. {repo.get('name', 'Не указано')}\\n"
            result += f"   Ссылка: {repo.get('html_url', 'Не указано')}\\n"
            result += f"   Звёзд: {repo.get('stargazers_count', 0)}\\n"
            result += f"   Язык: {repo.get('language', 'Не указан')}\\n"
            result += f"   Видимость: {repo.get('visibility', 'Не указана')}\\n"
            result += f"   Ветка по умолчанию: {repo.get('default_branch', 'Не указана')}\\n"
            result += f"{'-' * 50}\\n"
            i += 1
        return result
    else:
        return f"Ошибка {response.status_code}: {response.json().get('message', 'Неизвестная ошибка')}"

def search_repositories(query):
    url = f"{GITHUB_API_URL}/search/repositories"
    params = {"q": query}
    response = requests.get(url, params=params)
    if response.status_code == 200:
        search_results = response.json()
        items = search_results.get("items", [])
        if not items:
            return f"По запросу '{query}' ничего не найдено."
        result = f"\\n{'=' * 60}\\n"
        result += f"РЕЗУЛЬТАТЫ ПОИСКА: \\'{query}\\'\n"
        result += f"{'=' * 60}\\n"
        result += f"Найдено: {search_results.get('total_count', 0)} репозиториев\\n"
        result += f"{'=' * 60}\\n\\n"

        i = 1
        for item in items[:10]:
            result += f"{i}. {item.get('name', 'Не указано')}\\n"
            result += f"   Владелец: {item.get('owner', {}).get('login', 'Не указан')}\\n"
            result += f"   Ссылка: {item.get('html_url', 'Не указано')}\\n"
            result += f"   Звёзд: {item.get('stargazers_count', 0)}\\n"
            result += f"   Язык: {item.get('language', 'Не указан')}\\n"
            result += f"   Видимость: {item.get('visibility', 'Не указана')}\\n"
            if item.get('description'):
                desc = item.get('description')
                if len(desc) > 100:
                    desc = desc[:100] + '...'
                result += f"   Описание: {desc}\\n"
            result += f"{'-' * 50}\\n"
            i += 1
        return result
    else:
        return f"Ошибка {response.status_code}: {response.json().get('message', 'Неизвестная ошибка')}"

class GitHubClientApp:
    def __init__(self, root):
        self.root = root
        self.root.title("GITHUB API КЛИЕНТ")
        self.root.geometry("750x650")

        main_frame = ttk.Frame(root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        button_frame = ttk.Frame(main_frame)
        button_frame.pack(pady=10, fill=tk.X)

        ttk.Button(button_frame, text="1. Профиль пользователя", command=self.show_profile).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="2. Репозитории пользователя", command=self.show_repos).pack(side=tk.LEFT, padx=5)
        ttk.Button(button_frame, text="3. Поиск репозиториев", command=self.search_repos).pack(side=tk.LEFT, padx=5)

        self.input_frame = ttk.Frame(main_frame)

        self.input_label = ttk.Label(self.input_frame, text="Введите имя пользователя или запрос:")
        self.input_entry = ttk.Entry(self.input_frame, width=40)

        self.input_label.pack(side=tk.LEFT, padx=(0, 5))
        self.input_entry.pack(side=tk.LEFT, expand=True, fill=tk.X)

        control_frame = ttk.Frame(main_frame)
        control_frame.pack(pady=5, fill=tk.X)

        self.action_button = ttk.Button(control_frame, text="Выполнить", command=self.execute_action)
        self.action_button.pack(side=tk.LEFT, padx=5)

        ttk.Button(control_frame, text="Выход", command=self.root.destroy).pack(side=tk.RIGHT)

        self.output_area = tk.Text(main_frame, wrap=tk.WORD, height=25, state='disabled')
        self.output_area.pack(pady=(10, 0), fill=tk.BOTH, expand=True)

    def show_profile(self):
        self.clear_input()
        self.input_label.config(text="Введите имя пользователя:")
        self.current_action = "profile"

    def show_repos(self):
        self.clear_input()
        self.input_label.config(text="Введите имя пользователя:")
        self.current_action = "repos"

    def search_repos(self):
        self.clear_input()
        self.input_label.config(text="Введите название репозитория для поиска:")
        self.current_action = "search"

    def clear_input(self):
        self.input_entry.delete(0, tk.END)
        self.output_area.config(state='normal')
        self.output_area.delete(1.0, tk.END)
        self.output_area.config(state='disabled')

    def execute_action(self):
        user_input = self.input_entry.get().strip()
        if not user_input:
            return
        self.output_area.config(state='normal')
        self.output_area.delete(1.0, tk.END)
        self.output_area.insert(tk.END, "Загрузка...")
        self.output_area.config(state='disabled')
        self.root.update_idletasks()
        if self.current_action == "profile":
            result_text = get_user_profile(user_input)
        elif self.current_action == "repos":
            result_text = get_user_repositories(user_input)
        elif self.current_action == "search":
            result_text = search_repositories(user_input)
        else:
            result_text = "Действие не выбрано."
        self.output_area.config(state='normal')
        self.output_area.delete(1.0, tk.END)
        self.output_area.insert(tk.END, result_text)
        self.output_area.config(state='disabled')

if __name__ == "__main__":
    root = tk.Tk()
    app = GitHubClientApp(root)
    root.mainloop()