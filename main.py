"""
main.py — точка входу програми «Персональний помічник».

Запуск: python main.py

Головний цикл читає команди користувача, передає їх
відповідним функціям і виводить результат.
Дані зберігаються автоматично після кожної зміни.
"""

import sys
import os

# Додаємо папку пакету до шляху щоб імпорти працювали
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "personal_assistant"))

from storage import save_data, load_data
from utils import parse_input
from contact_commands import (
    add_contact,
    add_full_contact,
    show_contact,
    all_contacts,
    find_contact,
    edit_contact,
    delete_contact,
    show_birthdays,
)
from note_commands import (
    add_note,
    show_note,
    all_notes,
    find_note,
    edit_note,
    delete_note,
    add_tag_to_note,
    find_by_tag,
    sort_notes_by_tags,
)


# ─────────────────────────────────────────────
#  МЕНЮ — показується лише при старті
# ─────────────────────────────────────────────

MENU = """
╔══════════════════════════════════════════════════╗
║          ПЕРСОНАЛЬНИЙ ПОМІЧНИК  v1.0             ║
╠══════════════════════════════════════════════════╣
║  КОНТАКТИ                                        ║
║  add-contact <ім'я> <телефон>  — додати контакт  ║
║  add-full-contact <ім'я>       — детальне додав. ║
║  show-contact <ім'я>           — показати        ║
║  all-contacts                  — всі контакти    ║
║  find-contact <запит>          — пошук           ║
║  edit-contact <ім'я> <поле> <значення>           ║
║  delete-contact <ім'я>         — видалити        ║
║  birthdays <днів>              — дні народження  ║
╠══════════════════════════════════════════════════╣
║  НОТАТКИ                                         ║
║  add-note <заголовок>          — додати нотатку  ║
║  show-note <заголовок>         — показати        ║
║  all-notes                     — всі нотатки     ║
║  find-note <запит>             — пошук           ║
║  edit-note <заголовок>         — редагувати      ║
║  delete-note <заголовок>       — видалити        ║
║  add-tag <заголовок> <тег>     — додати тег      ║
║  find-by-tag <тег>             — пошук за тегом  ║
║  sort-by-tags                  — сортування      ║
╠══════════════════════════════════════════════════╣
║  help  — показати меню    exit — вийти           ║
╚══════════════════════════════════════════════════╝
"""


# ─────────────────────────────────────────────
#  ТАБЛИЦЯ КОМАНД
# ─────────────────────────────────────────────

def build_commands(book, notebook) -> dict:
    """
    Будує словник команда → функція.

    Використовуємо lambda щоб передати book/notebook
    у кожну функцію без глобальних змінних.
    """
    return {
        # Контакти
        "add-contact":      lambda args: add_contact(args, book),
        "add-full-contact": lambda args: add_full_contact(args, book),
        "show-contact":     lambda args: show_contact(args, book),
        "all-contacts":     lambda args: all_contacts(args, book),
        "find-contact":     lambda args: find_contact(args, book),
        "edit-contact":     lambda args: edit_contact(args, book),
        "delete-contact":   lambda args: delete_contact(args, book),
        "birthdays":        lambda args: show_birthdays(args, book),
        # Нотатки
        "add-note":         lambda args: add_note(args, notebook),
        "show-note":        lambda args: show_note(args, notebook),
        "all-notes":        lambda args: all_notes(args, notebook),
        "find-note":        lambda args: find_note(args, notebook),
        "edit-note":        lambda args: edit_note(args, notebook),
        "delete-note":      lambda args: delete_note(args, notebook),
        "add-tag":          lambda args: add_tag_to_note(args, notebook),
        "find-by-tag":      lambda args: find_by_tag(args, notebook),
        "sort-by-tags":     lambda args: sort_notes_by_tags(args, notebook),
    }


# ─────────────────────────────────────────────
#  ГОЛОВНИЙ ЦИКЛ
# ─────────────────────────────────────────────

def main():
    """
    Головна функція програми.

    1. Завантажує дані з диску (або створює порожні при першому запуску).
    2. Показує меню.
    3. Запускає цикл: читає команду → виконує → виводить результат.
    4. Зберігає дані після кожної команди що змінює дані.
    5. Завершується при команді exit/quit/close.
    """
    # Завантажуємо збережені дані
    book, notebook = load_data()

    # Меню показується ТІЛЬКИ при старті — вимога ТЗ
    print(MENU)
    print("Дані завантажено. Введи команду або 'help' для меню.\n")

    # Команди після яких треба зберігати дані
    SAVE_COMMANDS = {
        "add-contact", "add-full-contact", "edit-contact",
        "delete-contact", "add-note", "edit-note", "delete-note",
        "add-tag",
    }

    while True:
        try:
            user_input = input(">>> ").strip()
        except (KeyboardInterrupt, EOFError):
            # Ctrl+C або Ctrl+D — виходимо коректно
            print("\nДо побачення!")
            save_data(book, notebook)
            break

        if not user_input:
            continue

        command, args = parse_input(user_input)

        # Команди виходу
        if command in ("exit", "quit", "close"):
            print("До побачення!")
            save_data(book, notebook)
            break

        # Команда help — показати меню
        if command == "help":
            print(MENU)
            continue

        # Виконуємо команду
        commands = build_commands(book, notebook)

        if command in commands:
            result = commands[command](args)
            if result:
                print(result)

            # Зберігаємо після команд що змінюють дані
            if command in SAVE_COMMANDS:
                save_data(book, notebook)
        else:
            print(f"Невідома команда: '{command}'. Введи 'help' щоб побачити список команд.")


if __name__ == "__main__":
    main()