"""
note_commands.py — всі команди для роботи з нотатками.

Кожна функція відповідає одній CLI-команді.
Декоратор @input_error перехоплює помилки вводу.
"""

from notebook import Note, NoteBook
from utils import input_error


@input_error
def add_note(args: list[str], notebook: NoteBook) -> str:
    """
    Додає нову нотатку в інтерактивному режимі.

    Використання: add-note <заголовок>
    Програма запитає текст і теги окремо.
    """
    if not args:
        return "Використання: add-note <заголовок>"

    title = " ".join(args)

    if notebook.find_by_title(title):
        return f"Нотатка '{title}' вже існує."

    text = input("Текст нотатки: ").strip()
    if not text:
        return "Текст не може бути порожнім. Нотатку не створено."

    note = Note(title, text)

    tags_input = input("Теги через кому (або Enter щоб пропустити): ").strip()
    if tags_input:
        for tag in tags_input.split(","):
            tag = tag.strip()
            if tag:
                note.add_tag(tag)

    notebook.add_note(note)
    return f"Нотатку '{title}' створено."


@input_error
def show_note(args: list[str], notebook: NoteBook) -> str:
    """
    Показує одну нотатку за заголовком.

    Використання: show-note <заголовок>
    """
    if not args:
        return "Використання: show-note <заголовок>"

    title = " ".join(args)
    note = notebook.find_by_title(title)
    if note is None:
        return f"Нотатку '{title}' не знайдено."
    return str(note)


@input_error
def all_notes(args: list[str], notebook: NoteBook) -> str:
    """
    Виводить усі нотатки.

    Використання: all-notes
    """
    return str(notebook)


@input_error
def find_note(args: list[str], notebook: NoteBook) -> str:
    """
    Шукає нотатки за заголовком або текстом.

    Використання: find-note <запит>
    """
    if not args:
        return "Використання: find-note <запит>"

    query = " ".join(args)
    results = notebook.search(query)

    if not results:
        return f"Нічого не знайдено за запитом '{query}'."

    separator = "\n" + "─" * 40 + "\n"
    return f"Знайдено {len(results)} нотаток:\n\n" + \
           separator.join(str(n) for n in results)


@input_error
def edit_note(args: list[str], notebook: NoteBook) -> str:
    """
    Редагує заголовок або текст нотатки.

    Використання: edit-note <заголовок>
    Програма запитає що саме змінити.
    """
    if not args:
        return "Використання: edit-note <заголовок>"

    title = " ".join(args)
    note = notebook.find_by_title(title)
    if note is None:
        return f"Нотатку '{title}' не знайдено."

    print(f"Редагуємо: {title}")
    print("1 — змінити заголовок")
    print("2 — змінити текст")
    choice = input("Що змінити (1/2): ").strip()

    if choice == "1":
        new_title = input("Новий заголовок: ").strip()
        note.edit_title(new_title)
        return f"Заголовок змінено на '{new_title}'."
    elif choice == "2":
        new_text = input("Новий текст: ").strip()
        note.edit_text(new_text)
        return "Текст нотатки змінено."
    else:
        return "Невірний вибір. Введи 1 або 2."


@input_error
def delete_note(args: list[str], notebook: NoteBook) -> str:
    """
    Видаляє нотатку за заголовком.

    Використання: delete-note <заголовок>
    """
    if not args:
        return "Використання: delete-note <заголовок>"

    title = " ".join(args)
    notebook.delete_note(title)
    return f"Нотатку '{title}' видалено."


@input_error
def add_tag_to_note(args: list[str], notebook: NoteBook) -> str:
    """
    Додає тег до існуючої нотатки.

    Використання: add-tag <заголовок> <тег>
    """
    if len(args) < 2:
        return "Використання: add-tag <заголовок> <тег>"

    tag = args[-1]
    title = " ".join(args[:-1])

    note = notebook.find_by_title(title)
    if note is None:
        return f"Нотатку '{title}' не знайдено."

    note.add_tag(tag)
    return f"Тег '#{tag.lower()}' додано до '{title}'."


@input_error
def find_by_tag(args: list[str], notebook: NoteBook) -> str:
    """
    Знаходить всі нотатки з певним тегом.

    Використання: find-by-tag <тег>
    """
    if not args:
        return "Використання: find-by-tag <тег>"

    tag = " ".join(args)
    results = notebook.find_by_tag(tag)

    if not results:
        return f"Нотаток з тегом '#{tag.lower()}' не знайдено."

    separator = "\n" + "─" * 40 + "\n"
    return f"Нотатки з тегом '#{tag.lower()}':\n\n" + \
           separator.join(str(n) for n in results)


@input_error
def sort_notes_by_tags(args: list[str], notebook: NoteBook) -> str:
    """
    Показує нотатки відсортовані за тегами (алфавітно).
    Нотатки без тегів — у кінці.

    Використання: sort-by-tags
    """
    sorted_notes = notebook.sort_by_tags()

    if not sorted_notes:
        return "Нотаток немає."

    separator = "\n" + "─" * 40 + "\n"
    return "Нотатки відсортовані за тегами:\n\n" + \
           separator.join(str(n) for n in sorted_notes)