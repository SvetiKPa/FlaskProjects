import os
from sqlalchemy import create_engine, func,select, Column, Integer, String,desc, and_
from pathlib import Path
from dotenv import load_dotenv
from sql_alchemy.db import DBConnector
from sql_alchemy.social_blogs_models import User, News

BASE_DIR = Path(__file__).parent.parent
load_dotenv(BASE_DIR / ".env")
DB_URL= os.getenv("DB_URL")
env_path = BASE_DIR / ".env"

engine = create_engine(
    url=DB_URL
)

with DBConnector(engine) as session:
    # Получить всех пользователей-авторов с рейтингом больше 5
    # Вывести id, first_name, rating.
    stmt = (select(User)
            .where(and_(User.role_id == 3, User.rating>5))
            )
    print(stmt)
    data = session.execute(stmt).scalars().all()
    print(data)
    for u in data:   #Type: User
        print(u.first_name)

"""
Получить все новости, которые не удалены и не модерированы
ТЗ:

Вывести id, title, created_at.
"""

"""
Найти всех пользователей, зарегистрированных в 2022 году
ТЗ:

Вывести id, first_name, created_at.
"""

"""
Получить количество новостей у каждого автора
ТЗ:

Вывести author_id, количество новостей.
"""

"""
Получить список всех пользователей с их ролями
ТЗ:

Вывести id, first_name, last_name, email и name роли.
"""

"""
Найти автора с наибольшим количеством новостей
ТЗ:

Вывести author_id, количество новостей.
Группировка по author_id.
"""

"""
Вывести средний рейтинг всех пользователей
"""

"""
Найти пользователей, у которых рейтинг выше среднего
ТЗ:

Вывести id, first_name, rating.
"""

"""
Получить пользователей вместе с их комментариями
ТЗ:

Вывести id, first_name, список комментариев (id, body).
"""

"""
Получить новости с их авторами
ТЗ:

Вывести id, title, author_id, имя автора.
Фильтровать только модерированные новости
"""

"""
Отметить новость как модерированную (moderated = 1)
ТЗ:

Найти новость по author_id = <author_id>.
"""

"""
Пометить пользователя как удалённого
ТЗ:

Найти пользователя по rating = 0.0.
"""