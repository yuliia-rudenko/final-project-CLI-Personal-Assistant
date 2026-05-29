"""
models.py — базові класи полів для контактів та нотаток.

Кожне поле — окремий клас, що наслідується від Field.
Валідація відбувається прямо в __init__, тому некоректні дані
ніколи не потраплять у систему.
"""

import re
from datetime import datetime


# ─────────────────────────────────────────────
#  БАЗОВИЙ КЛАС
# ─────────────────────────────────────────────

class Field:
    """
    Базовий клас для всіх полів запису.

    Зберігає значення у атрибуті value.
    Нащадки перевизначають __init__ і додають власну валідацію.
    """

    def __init__(self, value: str):
        self.value = value

    def __str__(self) -> str:
        """Повертає рядкове представлення значення поля."""
        return str(self.value)

    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self.value!r})"


# ─────────────────────────────────────────────
#  ПОЛЯ ДЛЯ КОНТАКТІВ
# ─────────────────────────────────────────────

class Name(Field):
    """
    Ім'я контакту. Обов'язкове поле — не може бути порожнім.

    Приклад:
        name = Name("Іван Петренко")
    """

    def __init__(self, value: str):
        if not value or not value.strip():
            raise ValueError("Ім'я не може бути порожнім.")
        super().__init__(value.strip())


class Phone(Field):
    """
    Номер телефону. Повинен містити рівно 10 цифр.
    Пробіли, дефіси та дужки ігноруються при перевірці.

    Приклад:
        phone = Phone("0501234567")
        phone = Phone("050-123-4567")   # теж коректно
    """

    PATTERN = re.compile(r"^\d{10}$")

    def __init__(self, value: str):
        cleaned = re.sub(r"[\s\-\(\)]", "", value)
        if not self.PATTERN.match(cleaned):
            raise ValueError(
                f"Некоректний номер: '{value}'. Потрібно рівно 10 цифр."
            )
        super().__init__(cleaned)


class Email(Field):
    """
    Електронна пошта. Перевіряється базовий формат user@domain.tld.

    Приклад:
        email = Email("ivan@example.com")
    """

    PATTERN = re.compile(r"^[\w\.\+\-]+@[\w\-]+\.[a-zA-Z]{2,}$")

    def __init__(self, value: str):
        stripped = value.strip()
        if not self.PATTERN.match(stripped):
            raise ValueError(
                f"Некоректна email-адреса: '{value}'."
            )
        super().__init__(stripped.lower())


class Address(Field):
    """
    Адреса проживання. Зберігається як є, без змін формату.

    Приклад:
        address = Address("м. Київ, вул. Хрещатик, 1")
    """

    def __init__(self, value: str):
        if not value or not value.strip():
            raise ValueError("Адреса не може бути порожньою.")
        super().__init__(value.strip())


class Birthday(Field):
    """
    День народження у форматі ДД.ММ.РРРР.

    Зберігає і рядок (value), і об'єкт date (self.date)
    для зручних порівнянь у логіці нагадувань.

    Приклад:
        bday = Birthday("15.03.1995")
        print(bday.date)   # datetime.date(1995, 3, 15)
    """

    DATE_FORMAT = "%d.%m.%Y"

    def __init__(self, value: str):
        try:
            self._date = datetime.strptime(value.strip(), self.DATE_FORMAT).date()
        except ValueError:
            raise ValueError(
                f"Некоректна дата: '{value}'. Формат: ДД.ММ.РРРР"
            )
        super().__init__(value.strip())

    @property
    def date(self):
        """Повертає день народження як об'єкт datetime.date."""
        return self._date


# ─────────────────────────────────────────────
#  ПОЛЯ ДЛЯ НОТАТОК
# ─────────────────────────────────────────────

class Tag(Field):
    """
    Тег (ключове слово) для нотатки.
    Зберігається у нижньому регістрі без пробілів по краях.

    Приклад:
        tag = Tag("робота")
        tag = Tag("Python")   # збережеться як "python"
    """

    def __init__(self, value: str):
        stripped = value.strip().lower()
        if not stripped:
            raise ValueError("Тег не може бути порожнім.")
        super().__init__(stripped)