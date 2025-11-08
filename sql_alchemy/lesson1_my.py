# "postgresql+psycopg2://my_user:strong_passw@localhost:5432/my_database"
# "mysql+pymysql://my_user:strong_passw@localhost:3306/my_database"
# "sqlite:///path/to/our/db/file.db"
# "sqlite:///:memory:"   #БД на лету (без файла)
#
#
# user = User(name="Igor")    #Transient
# session.add(user)           #Pending
# session.commit()            #Persistent

#https://docs.sqlalchemy.org/en/20/
#https://docs.sqlalchemy.org/en/20/orm/quickstart.html

from typing import Optional

from sqlalchemy import String, Integer, create_engine, ForeignKey, Text, Table, Column
from sqlalchemy.orm import (
    sessionmaker,
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship
)
from pathlib import Path

BASE_DIR: Path = Path(__file__).parent.parent
# print(BASE_DIR)
DB_PATH: Path = BASE_DIR / 'test_database.db'

engine = create_engine(
    url=f"sqlite:///{DB_PATH}",
    echo=True  #!!! ТОЛЬКО В РЕЖИМЕ ОТЛАДКИ!!
)

#экземпляр класса !!!  - фабрики - задекларированный класс создания Сессий
Session = sessionmaker(bind=engine)  # класс-фабрика ((  помогает штамповать сессии

#объект класса
session = Session()

# модель БД
class Base(DeclarativeBase):
    __abstract__ = True             #не создавай таблицу по этому классу-болванке
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )


users_projects_associations = Table(
    'users_projects',
    Base.metadata,
    Column('user_id', ForeignKey('users.id')),
    Column('project_id', ForeignKey('projects.id')),
)

#у одного юзера может быть много адресов (list)
class User(Base):  # 'users'
    __tablename__ = 'users'

    name: Mapped[str] = mapped_column(String(30))
    surname: Mapped[Optional[str]] = mapped_column(nullable=True)
    email: Mapped[str] = mapped_column(index=True, unique=True)
    rating: Mapped[float] = mapped_column(
        default=1.0,
    )
    age: Mapped[int]

    # не создается на уровне БД (только Пайтон)
    # Связь один-ко-многим с Address
    addresses: Mapped[list["Address"]] = relationship(
        'Address',
        back_populates='user'
    )
    # Связь многие-ко-многим с Project
    projects: Mapped[list["Project"]] = relationship(
        'Project',
        secondary=users_projects_associations,
        back_populates='users'
    )

    # Связь один-к-одному с Profile
    profile: Mapped["Profile"] = relationship(
        'Profile',
        back_populates='user',
        uselist=False
    )



class Project(Base):
    __tablename__ = 'projects'

    name: Mapped[str] = mapped_column(String(100))
    description: Optional[str] = mapped_column(
        Text,
        nullable=True
    )

    # Связь многие-ко-многим с User
    users: Mapped[list["Project"]] = relationship(
        'User',
        secondary=users_projects_associations,
        back_populates='projects'
    )

class Address(Base):
    __tablename__ = 'addresses'

    country: Mapped[str] = mapped_column(String(20))
    city: Mapped[str] = mapped_column(String(60))
    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey('users.id')
    )

    user: Mapped["User"] = relationship(  # НЕ СОЗДАЁТСЯ НА УРОВНЕ БАЗЫ ДАННЫХ
        'User',
        back_populates='addresses'
    )


class Profile(Base):
    __tablename__ = 'profiles'

    experience: Mapped[int]
    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey('user.id'),
        unique=True
    )
    user: Mapped["User"] = relationship(
        'User',
        back_populates='profile',
        uselist=False
    )

Base.metadata.create_all(bind=engine)



###########################    Основные параметры:
# relationship(
#     'ModelName',                    # Имя связанной модели
#     back_populates='field_name',    # Имя поля в связанной модели
#     uselist=False,                  # Для one-to-one
#     secondary=association_table,    # Для many-to-many
#     lazy='select',                  # Стратегия загрузки
#     cascade='all, delete-orphan'   # Каскадные операции
# )
#####################################

# Шаблон 1: Один ко многим
#
# class Parent(Base):
#     children: Mapped[List["Child"]] = relationship('Child', back_populates='parent')
#
# class Child(Base):
#     parent_id: Mapped[int] = mapped_column(ForeignKey('parents.id'))
#     parent: Mapped["Parent"] = relationship('Parent', back_populates='children')
#
# !!!!!!    Правило: У кого ForeignKey → тот получает один объект  !!!!!!!
#
# Шаблон 2: Один к одному
# class User(Base):
#     profile: Mapped["Profile"] = relationship('Profile', back_populates='user', uselist=False)
#
# class Profile(Base):
#     user_id: Mapped[int] = mapped_column(ForeignKey('users.id'), unique=True)
#     user: Mapped["User"] = relationship('User', back_populates='profile')
#
#!!!!!!   Правило: uselist=False + unique=True  !!!!!
#
# Шаблон 3: Многие ко многим
# Через ассоциативную таблицу  !!!!!!
# association_table = Table(
#     'association',
#     Base.metadata,
#     Column('left_id', ForeignKey('left.id'), primary_key=True),
#     Column('right_id', ForeignKey('right.id'), primary_key=True)
# )
#
# class Left(Base):
#     rights: Mapped[List["Right"]] = relationship('Right', secondary=association_table, back_populates='lefts')
#
# class Right(Base):
#     lefts: Mapped[List["Left"]] = relationship('Left', secondary=association_table, back_populates='rights')
#
#