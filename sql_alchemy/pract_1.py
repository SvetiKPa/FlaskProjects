# ТРЕБОВАНИЯ:
# - Уникальный идентификатор (BigInteger, автоинкремент)
# - Название минерала (строка, максимум 50 символов, уникальное)
# - Цвет минерала (строка, максимум 30 символов)
# - Твердость по шкале Мооса (число с плавающей точкой)
# ТРЕБОВАНИЯ:
# - Уникальный идентификатор
# - Название салона (строка, максимум 50 символов)
# - Местоположение салона (строка, максимум 100 символов)
# - Ограничение уникальности: комбинация (название + местоположение)
# должна быть уникальной

from sqlalchemy import String, Integer, Float, create_engine, ForeignKey, Text, Table, Column, BigInteger, \
    UniqueConstraint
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
DB_PATH: Path = BASE_DIR / 'minerals_database.db'

engine = create_engine(
    url=f"sqlite:///{DB_PATH}",
    echo=True  #!!! ТОЛЬКО В РЕЖИМЕ ОТЛАДКИ!!
)

class Base(DeclarativeBase):
    __abstract__ = True
    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )


class Minerals(Base):
    __tablename__ = 'minerals'
    name: Mapped[str] = mapped_column(String(50), unique=True)
    color: Mapped[str] = mapped_column(String(50))
    hardness: Mapped[float] = mapped_column(Float)

class Salon(Base):
    __tablename__ = 'salons'
    __table_args__ = (
        UniqueConstraint("name", "location", name='uq_name_locate'),
    )
    name: Mapped[str] = mapped_column(String(50))
    location: Mapped[str] = mapped_column(String(100))




Base.metadata.create_all(bind=engine)

#DML
Session = sessionmaker(bind=engine)  # класс-фабрика ((  помогает штамповать сессии
session = Session()

minerals = [Minerals(name="Diamand", color="a", hardness=1.8),
            Minerals(name="Diamand2", color="b", hardness=1.9),
            Minerals(name="Diamand3", color="c", hardness=1.5)
            ]

salons = [Salon(name="Salon1", location='address1'),
          Salon(name="Salon2", location='address2'),
          Salon(name="Salon2", location='address2')
          ]

# for mineral in minerals:
#     session.add(mineral)

for salon in salons:
    session.add(salon)


session.commit()
session.close()

