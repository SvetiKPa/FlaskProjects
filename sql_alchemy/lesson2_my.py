
#команда для выгрузки всех связей из сущ БД
# <user>:<password>@<host>:<port>/<db_name>
#sqlacodegen_v2 mysql+pymysql://ich1:ich1_password_ilovedbs@ich-edit.edu.itcareerhub.de:3306/social_blogs --outfile sqlalchemy_lessons/social_blogs_models.py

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
# print(f"Env file path: {env_path}")
# print(f"Env file exists: {env_path.exists()}")
# print(DB_URL)


engine = create_engine(
    url=DB_URL
)

# CRUD
from datetime import datetime

from pydantic import BaseModel, Field, EmailStr, model_validator
from sqlalchemy.orm import sessionmaker
from pydantic import BaseModel, Field, EmailStr, model_validator
from sql_alchemy.social_blogs_models import User


# Pydantic schema
class UserCreateSchema(BaseModel):
#флаг
    model_config = {
        "from_attributes": True
    }

    first_name: str = Field(..., max_length=25)
    last_name: str | None = Field(default=None, max_length=30)
    email: EmailStr
    password: str
    repeat_password: str
    phone: str | None = Field(default=None, max_length=45)
    role_id: int

    @model_validator(mode='after')
    def validate_password(self):
        if self.password != self.repeat_password:
            raise ValueError(
                '"password" and "repeat_password" fields must be the same'
            )

        return self

class RoleMiniSchema(BaseModel):
    id: int
    name: str

    model_config = {
        "from_attributes": True
    }


class UserResponseSchema(BaseModel):
    id: int
    first_name: str
    last_name: str | None
    email: str
    phone: str | None
    rating: float
    role: RoleMiniSchema | None
    deleted: int
    created_at: datetime
    updated_at: datetime | None
    deleted_at: datetime | None

    model_config = {
        "from_attributes": True
    }


class UserListResponse(BaseModel):
    users: list[UserResponseSchema]

#Вместо сессии делаем класс BDConnector()
# Session = sessionmaker(bind=engine)  # класс-фабрика ((  помогает штамповать сессии
# session = Session()
# session.close()

# class DBConnector():
#     def __enter__(self):
#         self.session = self.Session()
#         return self.session
#
#     def __exit__(self, exc_type, exc_val, exc_tb):
#         self.session.close()
#
# engine = create_engine(
#     url=DB_URL
# )


with DBConnector(engine) as session:
    # stmt = select(User).where(User.role_id==3)
    # stmt = select(User.email,
    #               User.role_id
    #               ).where(User.role_id==3)
    # stmt = select(User).where(User.role_id==3)

    stmt = select(User).where(User.rating>5)
    print("RAW QUERY")
    print(stmt)
    print("RAW QUERY")
    users = session.execute(stmt).scalars().all()
    # print(users)

    # for u in users:        #Type: User
    #     print(u.email)

    stmt = select(User).where(User.last_name.like("B%"))
    # print("RAW QUERY")
    # print(stmt)
    # print("RAW QUERY")
    data = session.execute(stmt).scalars().all()
    stmt = select(User).where(User.rating.between(5,7))
    print(data)

    # for u in users:        #Type: User
    #     print(u.email)

    stmt = (
        select(User.email, User.role_id)
        .where(
            and_(
                User.role_id == 3,
                User.rating < 6
            )
        ).order_by(User.rating)
    )
    data = session.execute(stmt).scalars().all()
    print(data)

    stmt = (
        select(
            User.role_id,
            func.avg(User.rating)
        ).group_by(User.role_id)
    )
    print(stmt)
    data = session.execute(stmt).all()

    stmt = (
        select(
            func.count(News.id)
        ).where(
            News.moderated==1
        )
    )
    data = session.execute(stmt).scalar()
    print(data)

#агрегирующие фенкции
# func.count() ● func.sum() ● func.avg() ● func.max() ● func.min()




