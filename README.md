# Персональний помічник

CLI-застосунок для керування контактами та нотатками.  
Фінальний проєкт курсу **Python Programming: Foundations and Best Practices** (GoIT Neoversity).

---

## Можливості

**Контакти**
- Зберігання імені, телефону, email, адреси та дня народження
- Пошук за іменем, телефоном або email
- Редагування та видалення контактів
- Нагадування про дні народження через N днів
- Валідація телефону (10 цифр) та email при введенні

**Нотатки**
- Додавання нотаток із заголовком і текстом
- Теги для нотаток — пошук і сортування за тегами (+10 балів)
- Редагування та видалення нотаток

**Збереження даних**
- Дані зберігаються у `~/.personal_assistant/` через `pickle`
- Не втрачаються після перезапуску програми

---

## Вимоги

- Python 3.10+

Перевір версію:
```bash
python3 --version
```

---

## Встановлення та запуск

### 1. Клонуй репозиторій
```bash
git clone https://github.com/yuliia-rudenko/final-project-CLI-Personal-Assistant.git
cd final-project-CLI-Personal-Assistant
```

### 2. Створи та активуй віртуальне оточення
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Запусти програму
```bash
python3 main.py
```

---

## Команди

### Контакти

| Команда | Опис | Приклад |
|---|---|---|
| `add-contact <ім'я> <телефон>` | Додати контакт або телефон | `add-contact Іван Петренко 0501234567` |
| `add-full-contact <ім'я>` | Додати контакт з усіма полями | `add-full-contact Марія Коваль` |
| `show-contact <ім'я>` | Показати контакт | `show-contact Іван Петренко` |
| `all-contacts` | Показати всі контакти | `all-contacts` |
| `find-contact <запит>` | Пошук за іменем / телефоном / email | `find-contact іван` |
| `edit-contact <ім'я> <поле> <значення>` | Редагувати поле контакту | `edit-contact Іван Петренко phone 0671112233` |
| `delete-contact <ім'я>` | Видалити контакт | `delete-contact Іван Петренко` |
| `birthdays <днів>` | Дні народження через N днів | `birthdays 7` |

**Поля для `edit-contact`:** `phone`, `email`, `address`, `birthday`, `name`

### Нотатки

| Команда | Опис | Приклад |
|---|---|---|
| `add-note <заголовок>` | Додати нотатку (запитає текст і теги) | `add-note Ідеї для проєкту` |
| `show-note <заголовок>` | Показати нотатку | `show-note Ідеї для проєкту` |
| `all-notes` | Показати всі нотатки | `all-notes` |
| `find-note <запит>` | Пошук за заголовком або текстом | `find-note python` |
| `edit-note <заголовок>` | Редагувати нотатку | `edit-note Ідеї для проєкту` |
| `delete-note <заголовок>` | Видалити нотатку | `delete-note Ідеї для проєкту` |
| `add-tag <заголовок> <тег>` | Додати тег до нотатки | `add-tag Ідеї для проєкту python` |
| `find-by-tag <тег>` | Знайти нотатки за тегом | `find-by-tag python` |
| `sort-by-tags` | Сортувати нотатки за тегами | `sort-by-tags` |

### Інші команди

| Команда | Опис |
|---|---|
| `help` | Показати меню з командами |
| `exit` / `quit` / `close` | Вийти з програми |

---

## Структура проєкту

```
final-project-CLI-Personal-Assistant/
├── personal_assistant/
│   ├── __init__.py           # Python-пакет
│   ├── models.py             # Класи полів з валідацією
│   ├── address_book.py       # Record і AddressBook
│   ├── notebook.py           # Note і NoteBook
│   ├── storage.py            # Збереження через pickle
│   ├── contact_commands.py   # Команди для контактів
│   ├── note_commands.py      # Команди для нотаток
│   └── utils.py              # Декоратор input_error, parse_input
├── main.py                   # Точка входу, головний цикл
├── README.md
└── .gitignore
```

---

## Приклад роботи

```
>>> add-full-contact Іван Петренко
Телефон (або Enter щоб пропустити): 0501234567
Email (або Enter щоб пропустити): ivan@example.com
Адреса (або Enter щоб пропустити): м. Київ
День народження ДД.ММ.РРРР (або Enter щоб пропустити): 15.03.1990
Контакт 'Іван Петренко' успішно створено.

>>> birthdays 365
Дні народження у наступні 365 днів:
  Іван Петренко (15.03.1990) — через 290 днів

>>> add-note Ідеї для проєкту
Текст нотатки: Написати CLI помічник на Python
Теги через кому (або Enter щоб пропустити): python, goit
Нотатку 'Ідеї для проєкту' створено.

>>> find-by-tag python
Нотатки з тегом '#python':
Заголовок: Ідеї для проєкту
Текст:     Написати CLI помічник на Python
Теги:      #python, #goit
```

---

## Автор

Юлія Руденко — GoIT Neoversity, Python Programming: Foundations and Best Practices