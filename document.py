from __future__ import annotations

from typing import Any

from models import Shape
from visitors.base import ShapeVisitor


class DrawingDocument:
    def __init__(self) -> None:
        self._shapes: list[Shape] = []

    def add(self, shape: Shape) -> None:
        self._shapes.append(shape)

    def remove(self, shape: Shape) -> None:
        self._shapes.remove(shape)

    def shapes(self) -> tuple[Shape, ...]:
        return tuple(self._shapes)

    def move_all(self, dx: float, dy: float) -> None:
        for shape in self._shapes:
            shape.move(dx, dy)

    def accept(self, visitor: ShapeVisitor) -> list[Any]:
        """
        Передать все фигуры документа посетителю.

        Документ отвечает только за обход коллекции. Что именно делать
        с каждой фигурой, решает посетитель.
        """
        return [shape.accept(visitor) for shape in self._shapes]

    def duplicate(self, shape: Shape) -> Shape:
        """
        Добавить в документ независимую копию фигуры.

        Клиент не знает конкретный класс фигуры и не перечисляет её поля:
        копирование выполняет сам прототип через clone().
        """
        copy = shape.clone()
        self._shapes.append(copy)
        return copy

    def clone(self) -> "DrawingDocument":
        """Создать независимую копию документа со всеми фигурами."""
        copy = DrawingDocument()
        for shape in self._shapes:
            copy.add(shape.clone())
        return copy
