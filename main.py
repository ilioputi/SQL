import string
passwords = {}

def check_password_strength(password):
    """Проверяет надежность пароля."""

    has_digit = any(char.isdigit() for char in password)
    has_upper = any(char.isupper() for char in password)
    has_special = any(char in string.punctuation for char in password)

    if len(password) < 8:
        return "Слабый"
    elif not (has_digit and has_upper and has_special):
        return "Средний"  
    else:
        return "Сильный"

def add_password(site, password):
    """Добавляет пароль для сайта."""

    strength = check_password_strength(password)
    passwords[site] = password  
    print(f"Пароль для сайта {site} добавлен. Оценка надежности: {strength}")

def show_all_passwords():
    """Показывает все сохраненные пары (сайт: пароль)."""

    if not passwords:
        print("Нет сохраненных паролей.")
        return

    print("Сохраненные пароли:")
    for site, password in passwords.items():
        print(f"Сайт: {site}, Пароль: {password}")

def find_password(site):
    """Ищет пароль по названию сайта."""

    if site in passwords:
        print(f"Пароль для сайта {site}: {passwords[site]}")
        return passwords[site]
    else:
        print(f"Пароль для сайта {site} не найден.")
        return None