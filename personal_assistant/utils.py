"""
utils.py — допоміжні інструменти для CLI-помічника.

Містить декоратор input_error який перехоплює типові помилки
вводу користувача без аварійного закриття програми.
"""

from functools import wraps


def input_error(func):
    """
    Декоратор для обробки помилок вводу користувача.

    Перехоплює найтиповіші помилки і повертає зрозуміле
    повідомлення замість того щоб програма впала з трейсбеком.

    Обробляє:
        ValueError  — некоректні дані (невірний телефон, email тощо)
        KeyError    — контакт або нотатку не знайдено
        IndexError  — не вистачає аргументів у команді

    Приклад:
        @input_error
        def add_contact(args, book):
            name, phone = args   # кине IndexError якщо args порожній
            ...
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            return f"Помилка значення: {e}"
        except KeyError as e:
            return f"Не знайдено: {e}"
        except IndexError:
            return "Помилка: недостатньо аргументів. Перевір команду."
    return wrapper


def parse_input(user_input: str) -> tuple[str, list[str]]:
    """
    Розбирає рядок введений користувачем на команду і аргументи.

    Перший токен — команда (приводиться до нижнього регістру).
    Решта токенів — аргументи у вигляді списку рядків.

    Args:
        user_input: рядок з терміналу

    Returns:
        кортеж (команда, [аргументи])

    Приклади:
        "add-contact Іван 0501234567"
            → ("add-contact", ["Іван", "0501234567"])
        "all-contacts"
            → ("all-contacts", [])
        "  EXIT  "
            → ("exit", [])
    """
    parts = user_input.strip().split()
    if not parts:
        return "", []
    command = parts[0].lower()
    args = parts[1:]
    return command, args