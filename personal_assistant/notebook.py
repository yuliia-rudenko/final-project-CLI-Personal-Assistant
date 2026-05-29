"""
notebook.py — класи Note і NoteBook.

Note     — одна нотатка з заголовком, текстом і тегами.
NoteBook — колекція нотаток з пошуком і сортуванням за тегами.
"""

from datetime import datetime
from typing import Optional

from models import Tag


# ─────────────────────────────────────────────
#  NOTE — ОДНА НОТАТКА
# ─────────────────────────────────────────────

class Note:
    """
    Зберігає одну нотатку.

    Атрибути:
        title    — заголовок нотатки (обов'язковий)
        text     — текст нотатки (обов'язковий)
        tags     — список тегів Tag (необов'язково, для +10 балів)
        created  — дата і час створення (заповнюється автоматично)

    Приклад:
        note = Note("Ідеї", "Написати проєкт на Python")
        note.add_tag("python")
        note.add_tag("навчання")
    """

    def __init__(self, title: str, text: str):
        if not title or not title.strip():
            raise ValueError("Заголовок нотатки не може бути порожнім.")
        if not text or not text.strip():
            raise ValueError("Текст нотатки не може бути порожнім.")

        self.title: str = title.strip()
        self.text: str = text.strip()
        self.tags: list[Tag] = []
        # Зберігаємо час створення — корисно для сортування
        self.created: datetime = datetime.now()

    # ── Теги ──────────────────────────────────

    def add_tag(self, tag: str) -> None:
        """
        Додає тег до нотатки.
        Якщо такий тег вже є — нічого не робить.

        Args:
            tag: рядок-тег (зберігається у нижньому регістрі)
        """
        new_tag = Tag(tag)
        # Не додаємо дублікати
        if new_tag.value not in [t.value for t in self.tags]:
            self.tags.append(new_tag)

    def remove_tag(self, tag: str) -> None:
        """
        Видаляє тег з нотатки.

        Args:
            tag: рядок-тег для видалення

        Raises:
            ValueError: якщо такого тегу немає
        """
        tag_lower = tag.strip().lower()
        for t in self.tags:
            if t.value == tag_lower:
                self.tags.remove(t)
                return
        raise ValueError(f"Тег '{tag}' не знайдено.")

    def has_tag(self, tag: str) -> bool:
        """
        Перевіряє чи є у нотатки певний тег.

        Args:
            tag: рядок-тег для перевірки

        Returns:
            True якщо тег є, False якщо ні
        """
        return tag.strip().lower() in [t.value for t in self.tags]

    def tags_str(self) -> str:
        """Повертає теги через кому або '—' якщо тегів немає."""
        if not self.tags:
            return "—"
        return ", ".join(f"#{t.value}" for t in self.tags)

    # ── Редагування ───────────────────────────

    def edit_title(self, new_title: str) -> None:
        """Змінює заголовок нотатки."""
        if not new_title or not new_title.strip():
            raise ValueError("Заголовок не може бути порожнім.")
        self.title = new_title.strip()

    def edit_text(self, new_text: str) -> None:
        """Змінює текст нотатки."""
        if not new_text or not new_text.strip():
            raise ValueError("Текст не може бути порожнім.")
        self.text = new_text.strip()

    # ── Представлення ─────────────────────────

    def __str__(self) -> str:
        """Повертає форматований рядок з усіма даними нотатки."""
        created_str = self.created.strftime("%d.%m.%Y %H:%M")
        return (
            f"Заголовок: {self.title}\n"
            f"Текст:     {self.text}\n"
            f"Теги:      {self.tags_str()}\n"
            f"Створено:  {created_str}"
        )

    def __repr__(self) -> str:
        return f"Note(title={self.title!r})"


# ─────────────────────────────────────────────
#  NOTEBOOK — КНИГА НОТАТОК
# ─────────────────────────────────────────────

class NoteBook:
    """
    Колекція нотаток з пошуком і сортуванням за тегами.

    Нотатки зберігаються у списку self.notes.
    Пошук можливий за заголовком, текстом або тегом.

    Приклад:
        book = NoteBook()
        book.add_note(Note("Ідеї", "Написати проєкт"))
        results = book.search("проєкт")
    """

    def __init__(self):
        self.notes: list[Note] = []

    # ── Додавання / видалення ─────────────────

    def add_note(self, note: Note) -> None:
        """
        Додає нотатку до книги.

        Args:
            note: об'єкт Note для додавання
        """
        self.notes.append(note)

    def delete_note(self, title: str) -> None:
        """
        Видаляє нотатку за заголовком.

        Args:
            title: заголовок нотатки для видалення

        Raises:
            ValueError: якщо нотатку не знайдено
        """
        note = self.find_by_title(title)
        if note is None:
            raise ValueError(f"Нотатку '{title}' не знайдено.")
        self.notes.remove(note)

    # ── Пошук ─────────────────────────────────

    def find_by_title(self, title: str) -> Optional[Note]:
        """
        Знаходить нотатку за точним заголовком (без урахування регістру).

        Returns:
            об'єкт Note або None якщо не знайдено
        """
        title_lower = title.strip().lower()
        for note in self.notes:
            if note.title.lower() == title_lower:
                return note
        return None

    def search(self, query: str) -> list[Note]:
        """
        Шукає нотатки за частковим збігом у заголовку або тексті.

        Args:
            query: рядок для пошуку

        Returns:
            список Note що відповідають запиту
        """
        query_lower = query.strip().lower()
        results = []
        for note in self.notes:
            if (query_lower in note.title.lower() or
                    query_lower in note.text.lower()):
                results.append(note)
        return results

    def find_by_tag(self, tag: str) -> list[Note]:
        """
        Знаходить усі нотатки з певним тегом.

        Args:
            tag: рядок-тег для пошуку

        Returns:
            список Note що мають цей тег
        """
        return [note for note in self.notes if note.has_tag(tag)]

    def sort_by_tags(self) -> list[Note]:
        """
        Повертає нотатки відсортовані за тегами (алфавітно).

        Нотатки без тегів — у кінці списку.

        Returns:
            новий відсортований список Note
        """
        # Нотатки з тегами — сортуємо за першим тегом алфавітно
        with_tags = [n for n in self.notes if n.tags]
        without_tags = [n for n in self.notes if not n.tags]

        with_tags.sort(key=lambda n: n.tags[0].value)
        return with_tags + without_tags

    # ── Представлення ─────────────────────────

    def __str__(self) -> str:
        """Повертає список усіх нотаток або повідомлення що книга порожня."""
        if not self.notes:
            return "Нотаток немає."
        separator = "\n" + "─" * 40 + "\n"
        return separator.join(str(n) for n in self.notes)

    def __len__(self) -> int:
        """Повертає кількість нотаток у книзі."""
        return len(self.notes)