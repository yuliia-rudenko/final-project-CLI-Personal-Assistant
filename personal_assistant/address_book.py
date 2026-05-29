"""
address_book.py — класи Record і AddressBook.

Record    — один контакт з усіма його полями.
AddressBook — колекція контактів (наслідується від UserDict).
"""

from collections import UserDict
from datetime import date, timedelta
from typing import Optional

from models import Name, Phone, Email, Address, Birthday


# ─────────────────────────────────────────────
#  RECORD — ОДИН КОНТАКТ
# ─────────────────────────────────────────────

class Record:
    """
    Зберігає інформацію про один контакт.

    Обов'язкове поле: name (ім'я).
    Необов'язкові: phones (список), email, address, birthday.

    Приклад:
        record = Record("Іван Петренко")
        record.add_phone("0501234567")
        record.add_email("ivan@example.com")
    """

    def __init__(self, name: str):
        # Name — обов'язкове поле, одразу валідується
        self.name = Name(name)

        # Телефонів може бути кілька — зберігаємо списком
        self.phones: list[Phone] = []

        # Ці поля одиничні — або є, або None
        self.email: Optional[Email] = None
        self.address: Optional[Address] = None
        self.birthday: Optional[Birthday] = None

    # ── Телефони ──────────────────────────────

    def add_phone(self, phone: str) -> None:
        """
        Додає номер телефону до контакту.
        Якщо такий номер вже є — нічого не робить.

        Args:
            phone: рядок з номером (10 цифр)
        """
        # Phone сам перевірить формат і кине ValueError якщо некоректно
        new_phone = Phone(phone)
        # Перевіряємо чи такий номер вже не існує
        if new_phone.value not in [p.value for p in self.phones]:
            self.phones.append(new_phone)

    def remove_phone(self, phone: str) -> None:
        """
        Видаляє номер телефону з контакту.

        Args:
            phone: рядок з номером для видалення

        Raises:
            ValueError: якщо такого номера немає
        """
        phone_obj = self._find_phone_obj(phone)
        if phone_obj is None:
            raise ValueError(f"Телефон {phone} не знайдено.")
        self.phones.remove(phone_obj)

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        """
        Замінює старий номер на новий.

        Args:
            old_phone: номер який треба замінити
            new_phone: новий номер

        Raises:
            ValueError: якщо старий номер не знайдено
        """
        phone_obj = self._find_phone_obj(old_phone)
        if phone_obj is None:
            raise ValueError(f"Телефон {old_phone} не знайдено.")
        # Валідуємо новий номер через конструктор Phone
        validated = Phone(new_phone)
        # Замінюємо у списку на тому ж місці
        idx = self.phones.index(phone_obj)
        self.phones[idx] = validated

    def _find_phone_obj(self, phone: str) -> Optional[Phone]:
        """
        Шукає об'єкт Phone за рядком номера.
        Приватний метод — використовується всередині класу.

        Returns:
            об'єкт Phone або None якщо не знайдено
        """
        cleaned = phone.strip().replace("-", "").replace(" ", "")
        for p in self.phones:
            if p.value == cleaned:
                return p
        return None

    # ── Email ─────────────────────────────────

    def add_email(self, email: str) -> None:
        """Додає або замінює email контакту."""
        self.email = Email(email)

    def remove_email(self) -> None:
        """Видаляє email контакту."""
        self.email = None

    # ── Адреса ────────────────────────────────

    def add_address(self, address: str) -> None:
        """Додає або замінює адресу контакту."""
        self.address = Address(address)

    def remove_address(self) -> None:
        """Видаляє адресу контакту."""
        self.address = None

    # ── День народження ───────────────────────

    def add_birthday(self, birthday: str) -> None:
        """
        Додає або замінює день народження контакту.

        Args:
            birthday: рядок у форматі ДД.ММ.РРРР
        """
        self.birthday = Birthday(birthday)

    def remove_birthday(self) -> None:
        """Видаляє день народження контакту."""
        self.birthday = None

    def days_to_birthday(self) -> Optional[int]:
        """
        Повертає кількість днів до наступного дня народження.

        Returns:
            ціле число днів, або None якщо ДН не задано.
            0 означає що ДН сьогодні.
        """
        if self.birthday is None:
            return None

        today = date.today()
        bday = self.birthday.date

        # Переносимо ДН на поточний рік
        next_bday = bday.replace(year=today.year)

        # Якщо вже минув — беремо наступний рік
        if next_bday < today:
            next_bday = bday.replace(year=today.year + 1)

        return (next_bday - today).days

    # ── Представлення ─────────────────────────

    def __str__(self) -> str:
        """Повертає форматований рядок з усіма даними контакту."""
        phones_str = ", ".join(p.value for p in self.phones) or "—"
        email_str = self.email.value if self.email else "—"
        address_str = self.address.value if self.address else "—"
        birthday_str = self.birthday.value if self.birthday else "—"

        return (
            f"Ім'я:      {self.name.value}\n"
            f"Телефони:  {phones_str}\n"
            f"Email:     {email_str}\n"
            f"Адреса:    {address_str}\n"
            f"День нар.: {birthday_str}"
        )

    def __repr__(self) -> str:
        return f"Record(name={self.name.value!r})"


# ─────────────────────────────────────────────
#  ADDRESS BOOK — КНИГА КОНТАКТІВ
# ─────────────────────────────────────────────

class AddressBook(UserDict):
    """
    Колекція контактів. Наслідується від UserDict.

    Ключ словника — ім'я контакту (рядок у нижньому регістрі).
    Значення — об'єкт Record.

    Приклад:
        book = AddressBook()
        book.add_record(Record("Іван Петренко"))
        record = book.find("іван петренко")
    """

    def add_record(self, record: Record) -> None:
        """
        Додає запис до книги контактів.
        Ключем є ім'я у нижньому регістрі для зручного пошуку.

        Args:
            record: об'єкт Record для додавання
        """
        self.data[record.name.value.lower()] = record

    def find(self, name: str) -> Optional[Record]:
        """
        Шукає контакт за іменем (без урахування регістру).

        Args:
            name: ім'я або його частина

        Returns:
            об'єкт Record або None якщо не знайдено
        """
        return self.data.get(name.strip().lower())

    def delete(self, name: str) -> None:
        """
        Видаляє контакт з книги за іменем.

        Args:
            name: ім'я контакту для видалення

        Raises:
            KeyError: якщо контакт не знайдено
        """
        key = name.strip().lower()
        if key not in self.data:
            raise KeyError(f"Контакт '{name}' не знайдено.")
        del self.data[key]

    def search(self, query: str) -> list[Record]:
        """
        Шукає контакти за частковим збігом імені, телефону або email.

        Args:
            query: рядок для пошуку

        Returns:
            список Record що відповідають запиту
        """
        query = query.strip().lower()
        results = []

        for record in self.data.values():
            # Перевіряємо ім'я
            if query in record.name.value.lower():
                results.append(record)
                continue
            # Перевіряємо телефони
            if any(query in p.value for p in record.phones):
                results.append(record)
                continue
            # Перевіряємо email
            if record.email and query in record.email.value:
                results.append(record)

        return results

    def get_birthdays_in_days(self, days: int) -> list[Record]:
        """
        Повертає список контактів у яких день народження
        через задану кількість днів від сьогодні.

        Args:
            days: кількість днів (включно з сьогодні якщо days=0)

        Returns:
            список Record з відповідними ДН
        """
        result = []
        for record in self.data.values():
            if record.birthday is None:
                continue
            days_left = record.days_to_birthday()
            if days_left is not None and 0 <= days_left <= days:
                result.append(record)

        # Сортуємо за кількістю днів до ДН
        result.sort(key=lambda r: r.days_to_birthday())
        return result

    def __str__(self) -> str:
        """Повертає список усіх контактів або повідомлення що книга порожня."""
        if not self.data:
            return "Книга контактів порожня."
        separator = "\n" + "─" * 40 + "\n"
        return separator.join(str(r) for r in self.data.values())