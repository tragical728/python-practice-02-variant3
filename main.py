print("=== ПРОВЕРКА ХАРАКТЕРИСТИК ЧИСЛА ===")

def is_prime(number):
    if number < 2:
        return False
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True

try:
    number = int(input("Введите целое число: "))

    if number > 0:
        sign = "да"
        zero = "нет"
    elif number < 0:
        sign = "нет"
        zero = "нет"
    else:
        sign = "нет"
        zero = "да"

    even = "да" if number % 2 == 0 else "нет"
    divisible_by_3 = "да" if number % 3 == 0 else "нет"
    divisible_by_5 = "да" if number % 5 == 0 else "нет"

    digits = len(str(abs(number)))

    print(f"\nВаше число: {number}")
    print(f"Положительное: {sign}")
    print(f"Отрицательное: {'да' if number < 0 else 'нет'}")
    print(f"Ноль: {zero}")
    print(f"Четное: {even}")
    print(f"Делится на 3: {divisible_by_3}")
    print(f"Делится на 5: {divisible_by_5}")
    print(f"Простое: {'да' if is_prime(number) else 'нет'}")
    print(f"Количество цифр: {digits}")

except ValueError:
    print("Ошибка: необходимо ввести целое число.")
