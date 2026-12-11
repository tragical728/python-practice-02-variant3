import math

from cli_support import ArgumentParser, report_error, run


def is_prime(number):
    if number < 2:
        return False
    for i in range(2, math.isqrt(number) + 1):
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
            report_error(ValueError("Введите целое число."), "Ввод числа")


def ask_continue(prompt):
    """Спрашивает да/нет, пока пользователь не даст корректный ответ."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ["да", "д"]:
            return True
        if answer in ["нет", "н"]:
            return False
        report_error(ValueError("Введите «да» или «нет»."), "Ответ на вопрос о продолжении")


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


def interactive():
    print("=== ПРОВЕРКА ХАРАКТЕРИСТИК ЧИСЛА ===")
    while True:
        analyze(read_int())
        print()
        if not ask_continue("Проверить ещё одно число? (да/нет): "):
            break

    print("\nРабота программы завершена.")


def command_line():
    parser = ArgumentParser(description="Проверка характеристик числа", allow_abbrev=False)
    parser.add_argument("number", type=int, help="целое число")
    parser.add_argument("--prime", action="store_true", help="проверить простоту")
    parser.add_argument("--even", action="store_true", help="проверить чётность")
    parser.add_argument("--square", action="store_true", help="проверить, является ли число полным квадратом")
    parser.add_argument("--all", action="store_true", help="вывести все характеристики")
    try:
        args = parser.parse_args()
        if not (args.prime or args.even or args.square or args.all):
            parser.error("Укажите хотя бы один флаг проверки или --all.")
    except ValueError as error:
        report_error(error, "Разбор аргументов анализа числа")
        return 1

    number = args.number
    print(f"Number: {number}")
    if args.all:
        print("Positive: " + ("Yes" if number > 0 else "No"))
    if args.even or args.all:
        print("Even: " + ("Yes" if number % 2 == 0 else "No"))
    if args.all:
        print("Divisible by 3: " + ("Yes" if number % 3 == 0 else "No"))
        print("Divisible by 5: " + ("Yes" if number % 5 == 0 else "No"))
    if args.prime or args.all:
        print("Prime: " + ("Yes" if is_prime(number) else "No"))
    if args.square or args.all:
        print("Perfect square: " + ("Yes" if is_perfect_square(number) else "No"))
    if args.all:
        print(f"Number of digits: {len(str(abs(number)))}")


if __name__ == "__main__":
    raise SystemExit(run(interactive, command_line))
