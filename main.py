import random
import time

statistics = []  

def generate_hint(secret, guess):
    """Возвращает подсказку: 'Горячо!', 'Тепло', 'Холодно' плюс 'больше' или 'меньше'."""
    diff = abs(secret - guess)

    if diff <= 5:
        hint = "Горячо!"
    elif diff <= 15:
        hint = "Тепло"
    else:
        hint = "Холодно"

    if guess < secret:
        hint += " Больше."
    else:
        hint += " Меньше."

    return hint

def calculate_score(attempts, time_taken):
    """Вычисляет очки: максимум 100, минус 10 за попытку, бонус за скорость."""
    score = 100 - (attempts * 10)
    if time_taken < 15: 
        score += 20

    return max(0, score)  

def play_game(difficulty="normal"):
    """Основная логика игры."""

    if difficulty == "easy":
        min_num, max_num = 1, 50
    elif difficulty == "hard":
        min_num, max_num = 1, 200
    else:  
        min_num, max_num = 1, 100

    secret_number = random.randint(min_num, max_num)
    attempts = 0
    start_time = time.time()

    print(f"Я загадал число от {min_num} до {max_num}.  Попробуй угадать!")

    while True:
        try:
            guess = int(input("Твоя попытка: "))
        except ValueError:
            print("Пожалуйста, введи целое число.")
            continue

        attempts += 1
        hint = generate_hint(secret_number, guess)
        print(hint)

        if guess == secret_number:
            end_time = time.time()
            time_taken = end_time - start_time
            score = calculate_score(attempts, time_taken)
            print(f"Поздравляю! Ты угадал число {secret_number} за {attempts} попыток и {time_taken:.2f} секунд.")
            print(f"Твой счет: {score} очков.")
            statistics.append((score, attempts, time_taken)) 
            return

def show_statistics():
    """Показывает статистику игр."""

    if not statistics:
        print("Статистика пока отсутствует. Сыграйте хотя бы одну игру!")
        return

    print("Статистика игр:")
    for i, (score, attempts, time_taken) in enumerate(statistics):
        print(f"Игра {i+1}: Очки: {score}, Попытки: {attempts}, Время: {time_taken:.2f} секунд")

    best_score = max(s[0] for s in statistics)
    print(f"Лучший результат: {best_score} очков.")

def computer_guess(difficulty="normal"):
    """Режим, где пользователь загадывает, а компьютер отгадывает (бинарный поиск)."""

    if difficulty == "easy":
        min_num, max_num = 1, 50
    elif difficulty == "hard":
        min_num, max_num = 1, 200
    else: 
        min_num, max_num = 1, 100

    print(f"Загадайте число от {min_num} до {max_num}. Я попробую его угадать.")
    input("Нажмите Enter, когда будете готовы...")

    low = min_num
    high = max_num
    attempts = 0

    while low <= high:
        attempts += 1
        guess = (low + high) // 2
        print(f"Моя попытка: {guess}")
        feedback = input("Больше, меньше или угадал? (>, <, =): ")

        if feedback == "=":
            print(f"Я угадал! Число {guess} за {attempts} попыток.")
            return
        elif feedback == ">":
            low = guess + 1
        elif feedback == "<":
            high = guess - 1
        else:
            print("Некорректный ввод. Используйте >, < или =.")
while True:
    print("\nМеню:")
    print("1. Игра 'Угадай число' (вы угадываете)")
    print("2. Игра 'Угадай число' (компьютер угадывает)")
    print("3. Показать статистику")
    print("4. Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        difficulty = input("Выберите сложность (easy, normal, hard): ")
        play_game(difficulty)
    elif choice == "2":
        difficulty = input("Выберите сложность (easy, normal, hard): ")
        computer_guess(difficulty)
    elif choice == "3":
        show_statistics()
    elif choice == "4":
        break
    else:
        print("Некорректный ввод.")