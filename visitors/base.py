from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from models import Circle, Rectangle, TextLabel


class ShapeVisitor(ABC):
    """
    Интерфейс посетителя.

    Для каждого типа фигуры объявлен отдельный метод. Именно поэтому
    набор типов считается «закрытым»: новый тип фигуры потребует
    добавить сюда новый метод и реализовать его во всех посетителях.
    """

    @abstractmethod
    def visit_circle(self, shape: Circle) -> Any:
        ...

    @abstractmethod
    def visit_rectangle(self, shape: Rectangle) -> Any:
        ...

    @abstractmethod
    def visit_text(self, shape: TextLabel) -> Any:
        ...
