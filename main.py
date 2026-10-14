import math

print("=== ПРОВЕРКА ХАРАКТЕРИСТИК ЧИСЛА ===")


def is_prime(number):
    if number < 2:
        return False
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False
    return True


def is_perfect_square(number):
    """Является ли число квадратом целого числа (0, 1, 4, 9, 16, ...)."""
    if number < 0:
        return False
    root = math.isqrt(number)
    return root * root == number


def yes_no(condition):
    return "да" if condition else "нет"


def read_int():
    """Запрашивает целое число, пока ввод не будет корректным."""
    while True:
        try:
            return int(input("\nВведите число: "))
        except ValueError:
            print("Ошибка: необходимо ввести целое число.")


def ask_continue(prompt):
    """Спрашивает да/нет, пока пользователь не даст корректный ответ."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ["да", "д"]:
            return True
        if answer in ["нет", "н"]:
            return False
        print("Ошибка: введите «да» или «нет».")


def analyze(number):
    print(f"\nВаше число: {number}")
    print(f"Положительное: {yes_no(number > 0)}")
    print(f"Отрицательное: {yes_no(number < 0)}")
    print(f"Ноль: {yes_no(number == 0)}")
    print(f"Чётное: {yes_no(number % 2 == 0)}")
    print(f"Делится на 3: {yes_no(number % 3 == 0)}")
    print(f"Делится на 5: {yes_no(number % 5 == 0)}")
    print(f"Простое: {yes_no(is_prime(number))}")
    print(f"Полный квадрат: {yes_no(is_perfect_square(number))}")
    print(f"Количество цифр: {len(str(abs(number)))}")


while True:
    analyze(read_int())
    print()
    if not ask_continue("Проверить ещё одно число? (да/нет): "):
        break

print("\nРабота программы завершена.")
