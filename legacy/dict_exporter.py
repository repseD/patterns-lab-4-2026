from typing import Any

from visitors.export import ExportVisitor


def export_to_dict(shapes: tuple[Any, ...]) -> list[dict[str, Any]]:
    """
    Совместимый фасад над ExportVisitor.

    Публичный интерфейс функции сохранён для существующего кода и тестов,
    но внутри больше нет цепочки isinstance: операция вынесена в посетителя.
    """
    visitor = ExportVisitor()
    return [shape.accept(visitor) for shape in shapes]
