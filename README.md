# University Database — HW-06

Реалізація бази даних університету за допомогою SQLAlchemy, Alembic та PostgreSQL.

## Структура проєкту

```
├── models.py        # ORM-моделі (Group, Teacher, Subject, Student, Grade)
├── database.py      # Engine та SessionLocal
├── seed.py          # Наповнення БД випадковими даними через Faker
├── my_select.py     # 10 функцій вибірки (select_1 … select_10)
├── alembic/         # Міграції Alembic
│   ├── env.py
│   └── versions/
├── alembic.ini      # Конфігурація Alembic
├── .env             # DATABASE_URL (не потрапляє в git)
└── requirements.txt
```

## Схема бази даних

```
groups      ──< students >──< grades >── subjects >── teachers
```

| Таблиця    | Основні поля                                              |
|------------|-----------------------------------------------------------|
| `groups`   | `id`, `name`                                              |
| `teachers` | `id`, `fullname`                                          |
| `subjects` | `id`, `name`, `teacher_id` → teachers                     |
| `students` | `id`, `fullname`, `group_id` → groups                     |
| `grades`   | `id`, `student_id`, `subject_id`, `grade`, `date_of`      |

## Встановлення

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Налаштування

Створіть файл `.env` у корені проєкту:

```env
DATABASE_URL=postgresql+psycopg2://<user>:<password>@localhost:5432/<dbname>
```

## Запуск міграцій

```bash
alembic upgrade head
```

## Наповнення бази даних

```bash
python seed.py
```

Скрипт створює: **3 групи**, **4 викладачі**, **7 предметів**, **40 студентів**, **~600 оцінок**.

## Запити

Файл `my_select.py` містить 10 функцій:

| Функція               | Опис                                                             |
|-----------------------|------------------------------------------------------------------|
| `select_1()`          | 5 студентів з найвищим середнім балом                            |
| `select_2(subject_id)`| Студент з найвищим середнім балом з певного предмета             |
| `select_3(subject_id)`| Середній бал по групах з певного предмета                        |
| `select_4()`          | Середній бал по всій таблиці оцінок                              |
| `select_5(teacher_id)`| Курси певного викладача                                          |
| `select_6(group_id)`  | Список студентів у певній групі                                  |
| `select_7(group_id, subject_id)` | Оцінки студентів групи з певного предмета           |
| `select_8(teacher_id)`| Середній бал, який ставить певний викладач                       |
| `select_9(student_id)`| Курси, які відвідує певний студент                               |
| `select_10(student_id, teacher_id)` | Курси, які певному студенту читає певний викладач |

Запустити всі запити для перевірки:

```bash
python my_select.py
```
