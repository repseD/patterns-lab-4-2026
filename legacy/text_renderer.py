from typing import Any

from visitors.render import RenderVisitor


def render_text(shapes: tuple[Any, ...]) -> str:
    """
    Совместимый фасад над RenderVisitor.

    Публичный интерфейс функции сохранён для существующего кода и тестов,
    но внутри больше нет цепочки isinstance: операция вынесена в посетителя.
    """
    visitor = RenderVisitor()
    return "\n".join(shape.accept(visitor) for shape in shapes)
