# Модель должна содержать следующие поля:
# id: первичный ключ, целое число, авто-инкремент.
# name: строка, название категории, не должно быть пустым.
# Модель Question должна быть обновлена, чтобы включить ссылку на Category через внешний ключ.
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from src.models.base import Base

class Category(Base):
    __tablename__ = 'categories'

    name: Mapped[str] = mapped_column(String(255), nullable=False)

    # Связи
    polls: Mapped[list["Poll"]] = relationship(
        back_populates="category",               # Должно соответствовать имени атрибута в модели Poll
    )