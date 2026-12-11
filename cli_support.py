import argparse
from datetime import datetime
import sys


class ArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError(message)


def report_error(error, operation):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        with open("errors.log", "a", encoding="utf-8") as log:
            log.write(
                f"[{timestamp}] {type(error).__name__}: {error}\n"
                f"Message: {operation}\n"
            )
    except OSError as log_error:
        print(f"Не удалось записать ошибку в errors.log: {log_error}", file=sys.stderr)
    print(f"Ошибка: {error}", file=sys.stderr)


def run(interactive, command_line):
    try:
        if len(sys.argv) == 1:
            interactive()
            return 0
        return command_line()
    except EOFError:
        report_error(EOFError("Ввод завершён раньше времени."), "Чтение данных")
        return 1
