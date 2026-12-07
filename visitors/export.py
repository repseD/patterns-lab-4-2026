from typing import Any

from models import Circle, Rectangle, TextLabel
from visitors.base import ShapeVisitor


class ExportVisitor(ShapeVisitor):
    """Операция экспорта фигуры в словарь для последующей сериализации."""

    def visit_circle(self, shape: Circle) -> dict[str, Any]:
        return {
            "type": "circle",
            "x": shape.center.x,
            "y": shape.center.y,
            "radius": shape.radius,
        }

    def visit_rectangle(self, shape: Rectangle) -> dict[str, Any]:
        return {
            "type": "rectangle",
            "x": shape.top_left.x,
            "y": shape.top_left.y,
            "width": shape.width,
            "height": shape.height,
        }

    def visit_text(self, shape: TextLabel) -> dict[str, Any]:
        return {
            "type": "text",
            "x": shape.position.x,
            "y": shape.position.y,
            "text": shape.text,
        }
