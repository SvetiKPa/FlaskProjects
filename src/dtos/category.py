from pydantic import Field
from typing import Optional
from .base import BaseDTO, IDMixin, TimestampMixin

class CategoryBase(BaseDTO):
    """Базовая схема для категории"""
    name: str = Field(
        ...,
        min_length=1,
        max_length=255
    )

class CategoryCreate(CategoryBase):
    """Схема для создания категории"""
    pass

class CategoryUpdate(BaseDTO):
    """Схема для обновления категории"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)


class CategoryResponse(CategoryBase, IDMixin, TimestampMixin):
    """Схема для ответа с данными категории"""
    pass