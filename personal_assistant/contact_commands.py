"""
contact_commands.py — всі команди для роботи з контактами.

Кожна функція відповідає одній CLI-команді.
Декоратор @input_error перехоплює помилки вводу.
"""

from address_book import AddressBook, Record
from utils import input_error


@input_error
def add_contact(args: list[str], book: AddressBook) -> str:
    """
    Додає новий контакт або телефон до існуючого.

    Використання: add-contact <ім'я> <телефон>

    Якщо контакт з таким іменем вже існує — додає телефон до нього.
    Якщо ні — створює новий запис.
    """
    if len(args) < 2:
        return "Використання: add-contact <ім'я> <телефон>"

    # Ім'я може складатись з кількох слів — все крім останнього
    name = " ".join(args[:-1])
    phone = args[-1]

    record = book.find(name)
    if record:
        record.add_phone(phone)
        return f"Телефон {phone} додано до контакту '{record.name.value}'."
    else:
        record = Record(name)
        record.add_phone(phone)
        book.add_record(record)
        return f"Контакт '{name}' створено з телефоном {phone}."


@input_error
def add_full_contact(args: list[str], book: AddressBook) -> str:
    """
    Створює новий контакт з усіма полями в інтерактивному режимі.

    Використання: add-full-contact <ім'я>
    Програма запитає email, адресу і день народження по черзі.
    """
    if not args:
        return "Використання: add-full-contact <ім'я>"

    name = " ".join(args)
    if book.find(name):
        return f"Контакт '{name}' вже існує. Використай edit-contact."

    record = Record(name)

    # Інтерактивне введення необов'язкових полів
    phone = input("Телефон (або Enter щоб пропустити): ").strip()
    if phone:
        record.add_phone(phone)

    email = input("Email (або Enter щоб пропустити): ").strip()
    if email:
        record.add_email(email)

    address = input("Адреса (або Enter щоб пропустити): ").strip()
    if address:
        record.add_address(address)

    birthday = input("День народження ДД.ММ.РРРР (або Enter щоб пропустити): ").strip()
    if birthday:
        record.add_birthday(birthday)

    book.add_record(record)
    return f"Контакт '{name}' успішно створено."


@input_error
def show_contact(args: list[str], book: AddressBook) -> str:
    """
    Показує інформацію про один контакт.

    Використання: show-contact <ім'я>
    """
    if not args:
        return "Використання: show-contact <ім'я>"

    name = " ".join(args)
    record = book.find(name)
    if record is None:
        return f"Контакт '{name}' не знайдено."
    return str(record)


@input_error
def all_contacts(args: list[str], book: AddressBook) -> str:
    """
    Виводить усі контакти з книги.

    Використання: all-contacts
    """
    return str(book)


@input_error
def find_contact(args: list[str], book: AddressBook) -> str:
    """
    Шукає контакти за ім'ям, телефоном або email.

    Використання: find-contact <запит>
    """
    if not args:
        return "Використання: find-contact <запит>"

    query = " ".join(args)
    results = book.search(query)

    if not results:
        return f"Нічого не знайдено за запитом '{query}'."

    separator = "\n" + "─" * 40 + "\n"
    return f"Знайдено {len(results)} контакт(ів):\n\n" + \
           separator.join(str(r) for r in results)


@input_error
def edit_contact(args: list[str], book: AddressBook) -> str:
    """
    Редагує поле існуючого контакту.

    Використання: edit-contact <ім'я> <поле> <нове_значення>
    Поля: phone, email, address, birthday, name

    Приклади:
        edit-contact Іван Петренко phone 0671112233
        edit-contact Іван Петренко email new@mail.com
        edit-contact Іван Петренко birthday 20.05.1990
    """
    if len(args) < 3:
        return "Використання: edit-contact <ім'я> <поле> <значення>"

    # Поле — передостанній аргумент, значення — останній,
    # решта — ім'я (може бути кілька слів)
    field = args[-2].lower()
    value = args[-1]
    name = " ".join(args[:-2])

    record = book.find(name)
    if record is None:
        return f"Контакт '{name}' не знайдено."

    if field == "phone":
        # Для телефону: якщо є один — замінюємо, якщо немає — додаємо
        if record.phones:
            old_phone = record.phones[0].value
            record.edit_phone(old_phone, value)
            return f"Телефон змінено на {value}."
        else:
            record.add_phone(value)
            return f"Телефон {value} додано."

    elif field == "email":
        record.add_email(value)
        return f"Email змінено на {value}."

    elif field == "address":
        record.add_address(value)
        return f"Адресу змінено."

    elif field == "birthday":
        record.add_birthday(value)
        return f"День народження змінено на {value}."

    elif field == "name":
        # Перейменування: видаляємо старий запис, додаємо новий
        book.delete(name)
        record.name.value = value
        book.add_record(record)
        return f"Ім'я змінено на '{value}'."

    else:
        return f"Невідоме поле '{field}'. Доступні: phone, email, address, birthday, name"


@input_error
def delete_contact(args: list[str], book: AddressBook) -> str:
    """
    Видаляє контакт з книги.

    Використання: delete-contact <ім'я>
    """
    if not args:
        return "Використання: delete-contact <ім'я>"

    name = " ".join(args)
    book.delete(name)
    return f"Контакт '{name}' видалено."


@input_error
def show_birthdays(args: list[str], book: AddressBook) -> str:
    """
    Показує контакти у яких день народження через N днів.

    Використання: birthdays <кількість_днів>

    Приклад:
        birthdays 7    — покаже ДН на наступний тиждень
        birthdays 30   — покаже ДН на наступний місяць
    """
    if not args:
        return "Використання: birthdays <кількість_днів>"

    try:
        days = int(args[0])
        if days < 0:
            return "Кількість днів не може бути від'ємною."
    except ValueError:
        return "Кількість днів має бути цілим числом."

    results = book.get_birthdays_in_days(days)

    if not results:
        return f"Немає днів народження у наступні {days} днів."

    lines = [f"Дні народження у наступні {days} днів:\n"]
    for record in results:
        days_left = record.days_to_birthday()
        if days_left == 0:
            when = "сьогодні!"
        elif days_left == 1:
            when = "завтра!"
        else:
            when = f"через {days_left} днів"
        bday_str = record.birthday.value if record.birthday else "—"
        lines.append(f"  {record.name.value} ({bday_str}) — {when}")
    return "\n".join(lines)