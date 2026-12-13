
# Перевірка введеного числа

def check_number():
    try:
        number = int(input("Введіть додатне число: "))

        if number <= 0:
            raise ValueError("Число має бути більшим за нуль!")

        print("Число правильне:", number)

    except ValueError as error:
        print("Помилка:", error)


# Підрахунок кількості голосних літер

def count_vowels(text):
    vowels = "аеєиіїоуюяaeiou"
    count = 0

    for letter in text.lower():
        if letter in vowels:
            count += 1

    return count


# Перевірка введеного тексту

def check_text():
    text = input("Введіть текст: ")

    result = count_vowels(text)

    print("Кількість голосних літер:", result)


# Запуск програм
if __name__ == "__main__":
    check_number()
    check_text()
