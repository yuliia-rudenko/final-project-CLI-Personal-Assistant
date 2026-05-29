"""
storage.py — збереження та завантаження даних через pickle.

Зберігає AddressBook і NoteBook у папці користувача (~/.personal_assistant/).
Дані не втрачаються після перезапуску програми.
"""

import pickle
from pathlib import Path

from address_book import AddressBook
from notebook import NoteBook


# Папка для збереження у домашній директорії користувача
# Path.home() повертає /Users/username на Mac, C:/Users/username на Windows
DATA_DIR = Path.home() / ".personal_assistant"
CONTACTS_FILE = DATA_DIR / "contacts.pkl"
NOTES_FILE = DATA_DIR / "notes.pkl"


def ensure_data_dir() -> None:
    """
    Створює папку для даних якщо вона не існує.
    Викликається автоматично при збереженні.
    """
    DATA_DIR.mkdir(exist_ok=True)


def save_data(book: AddressBook, notebook: NoteBook) -> None:
    """
    Зберігає AddressBook і NoteBook на диск у форматі pickle.

    Pickle серіалізує Python-об'єкти у байти — зберігається
    повна структура зі всіма атрибутами.

    Args:
        book:     об'єкт AddressBook для збереження
        notebook: об'єкт NoteBook для збереження
    """
    ensure_data_dir()

    # Зберігаємо книгу контактів
    with open(CONTACTS_FILE, "wb") as f:
        pickle.dump(book, f)

    # Зберігаємо нотатки
    with open(NOTES_FILE, "wb") as f:
        pickle.dump(notebook, f)


def load_data() -> tuple[AddressBook, NoteBook]:
    """
    Завантажує дані з диску.

    Якщо файли не існують (перший запуск) — повертає
    порожні об'єкти AddressBook і NoteBook.

    Returns:
        кортеж (AddressBook, NoteBook)
    """
    # Завантажуємо книгу контактів
    if CONTACTS_FILE.exists():
        with open(CONTACTS_FILE, "rb") as f:
            book = pickle.load(f)
    else:
        # Перший запуск — створюємо порожню книгу
        book = AddressBook()

    # Завантажуємо нотатки
    if NOTES_FILE.exists():
        with open(NOTES_FILE, "rb") as f:
            notebook = pickle.load(f)
    else:
        # Перший запуск — створюємо порожню книгу нотаток
        notebook = NoteBook()

    return book, notebook