import random

# Словарь с вопросами и возможными ответами
questions = [
    {"вопрос": "Герой или злодей?", "ответы": ["Да", "Нет"]},
    {"вопрос": "Имеет суперспособности?", "ответы": ["Да", "Нет"]},
    {"вопрос": "Живет в городе?", "ответы": ["Да", "Нет"]},
    {"вопрос": "Любит приключения?", "ответы": ["Да", "Нет"]},
]

def get_answer(question):
    options = question[1]
    print(question["вопрос"] + ":")
    for i, option in enumerate(options, start=1):
        print(f"{i}. {option}")
    choice = input("Ваш выбор (1-2): ")
    return choice if choice in ["1", "2"] else get_answer(question)


def play_game():
    character_count = 0
    while character_count < len(questions):
        for question in questions:
            answer = get_answer(question)
            if answer == "1":
                # Логика для обработки положительного ответа
                character_count += 1
            else:
                # Логика для обработки отрицательного ответа
                character_count += 1
        guess = input("\nУгадайте, кого мы загадали: ")
        if guess == "":
            print("Игра окончена!")
            break
        elif guess == "Акинатор":
            print("Вы угадали!")
            break
        else:
            print("Не угадали. Попробуйте снова.")

        # Запуск игры


play_game()
