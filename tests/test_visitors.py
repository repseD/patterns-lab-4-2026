import math

import pytest

from document import DrawingDocument
from models import Circle, Point, Rectangle, Style, TextLabel
from visitors.export import ExportVisitor
from visitors.render import RenderVisitor
from visitors.stats import StatsVisitor


def build_document() -> DrawingDocument:
    document = DrawingDocument()
    document.add(Circle(Point(1, 2), 3, Style(fill="red")))
    document.add(Rectangle(Point(10, 20), 5, 6, Style(fill="blue")))
    document.add(TextLabel(Point(7, 8), "hello", Style(font_family="serif")))
    return document


def test_render_visitor_handles_all_shape_types() -> None:
    results = build_document().accept(RenderVisitor())

    assert results == [
        "Circle(center=(1, 2), radius=3, fill=red)",
        "Rectangle(top_left=(10, 20), size=5x6, fill=blue)",
        "Text(position=(7, 8), text='hello', font=serif)",
    ]


def test_export_visitor_handles_all_shape_types() -> None:
    results = build_document().accept(ExportVisitor())

    assert results == [
        {"type": "circle", "x": 1, "y": 2, "radius": 3},
        {"type": "rectangle", "x": 10, "y": 20, "width": 5, "height": 6},
        {"type": "text", "x": 7, "y": 8, "text": "hello"},
    ]


def test_stats_visitor_accumulates_state_between_visits() -> None:
    stats = StatsVisitor()

    build_document().accept(stats)

    assert stats.count_by_type == {"circle": 1, "rectangle": 1, "text": 1}
    assert stats.total_area == pytest.approx(math.pi * 3**2 + 5 * 6)


def test_one_shape_can_be_visited_by_different_visitors() -> None:
    circle = Circle(Point(1, 2), 3)

    rendered = circle.accept(RenderVisitor())
    exported = circle.accept(ExportVisitor())

    assert rendered.startswith("Circle(center=(1, 2)")
    assert exported["type"] == "circle"
    assert exported["radius"] == 3


def test_document_accept_returns_empty_list_for_empty_document() -> None:
    assert DrawingDocument().accept(RenderVisitor()) == []
