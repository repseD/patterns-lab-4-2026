from models import Circle, Rectangle, TextLabel
from visitors.base import ShapeVisitor


class RenderVisitor(ShapeVisitor):
    """Операция текстового вывода фигуры."""

    def visit_circle(self, shape: Circle) -> str:
        return (
            f"Circle(center=({shape.center.x}, {shape.center.y}), "
            f"radius={shape.radius}, fill={shape.style.fill})"
        )

    def visit_rectangle(self, shape: Rectangle) -> str:
        return (
            f"Rectangle(top_left=({shape.top_left.x}, {shape.top_left.y}), "
            f"size={shape.width}x{shape.height}, fill={shape.style.fill})"
        )

    def visit_text(self, shape: TextLabel) -> str:
        return (
            f"Text(position=({shape.position.x}, {shape.position.y}), "
            f"text={shape.text!r}, font={shape.style.font_family})"
        )
