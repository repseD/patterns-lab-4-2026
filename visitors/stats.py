import math

from models import Circle, Rectangle, TextLabel
from visitors.base import ShapeVisitor


class StatsVisitor(ShapeVisitor):
    """
    Дополнительная операция, показывающая расширяемость решения.

    Посетитель может хранить состояние между вызовами: здесь накапливаются
    количество фигур по типам и суммарная площадь.
    """

    def __init__(self) -> None:
        self.count_by_type: dict[str, int] = {}
        self.total_area: float = 0.0

    def _count(self, shape_type: str) -> None:
        self.count_by_type[shape_type] = self.count_by_type.get(shape_type, 0) + 1

    def visit_circle(self, shape: Circle) -> None:
        self.total_area += math.pi * shape.radius**2
        self._count("circle")

    def visit_rectangle(self, shape: Rectangle) -> None:
        self.total_area += shape.width * shape.height
        self._count("rectangle")

    def visit_text(self, shape: TextLabel) -> None:
        self._count("text")
