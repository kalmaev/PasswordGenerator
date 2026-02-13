import random

# Функция генерации одного пароля
def generate_password(length, chars):
    return ''.join(random.choice(chars) for _ in range(length))

# Функция безопасного числового ввода
def ask_int(question):
    while True:
        try:
            value = int(input(question))
            if value > 0:
                return value
            print("Введите число больше нуля.")
        except ValueError:
            print("Пожалуйста, вводи целое число.")

# Функция для ввода "yes" или "no"
def ask_yes_no(question):
    while True:
        answer = input(question).strip().lower()
        if answer in ['yes', 'no']:
            return answer
        print("Пожалуйста, вводи только 'yes' или 'no'.")

# Символы для пароля
digits = "0123456789"
lowercase_letters = "abcdefghijklmnopqrstuvwxyz"
uppercase_letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
punctuation = "!#$%&*+-=?@^_"
ambiguous_characters = "il1Lo0O"

print('Привет, давай создадим пароль.\n')

# Ввод данных пользователя
num_passwords = ask_int('1. Количество паролей: ')
length = ask_int('2. Длина пароля: ')
use_digits = ask_yes_no(f'3. Включать цифры {digits}? ')
use_upper = ask_yes_no(f'4. Включать прописные буквы {uppercase_letters}? ')
use_lower = ask_yes_no(f'5. Включать строчные буквы {lowercase_letters}? ')
use_symbols = ask_yes_no(f'6. Включать символы {punctuation}? ')
exclude_ambiguous = ask_yes_no(f'7. Исключать неоднозначные символы {ambiguous_characters}? ')

# Формируем набор символов
chars = ''
if use_digits == 'yes':
    chars += digits
if use_upper == 'yes':
    chars += uppercase_letters
if use_lower == 'yes':
    chars += lowercase_letters
if use_symbols == 'yes':
    chars += punctuation
if exclude_ambiguous == 'yes':
    for c in ambiguous_characters:
        chars = chars.replace(c, '')

# Проверка, что набор символов не пуст
if not chars:
    print("Ошибка: набор символов пуст! Пароль создать невозможно.")
else:
    passwords = [generate_password(length, chars) for _ in range(num_passwords)]
    print("\nСгенерированные пароли:")
    for p in passwords:
        print(p)
    
    # Сохраняем в файл
    with open("passwords.txt", "w", encoding="utf-8") as f:
        for p in passwords:
            f.write(p + "\n")
    print("\nВсе пароли сохранены в файл passwords.txt")
