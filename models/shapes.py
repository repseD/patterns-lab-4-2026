from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any

from .geometry import Point
from .style import Style

if TYPE_CHECKING:
    from visitors.base import ShapeVisitor


@dataclass
class Circle:
    center: Point
    radius: float
    style: Style = field(default_factory=Style)

    def move(self, dx: float, dy: float) -> None:
        self.center = Point(self.center.x + dx, self.center.y + dy)

    def accept(self, visitor: ShapeVisitor) -> Any:
        return visitor.visit_circle(self)

    def clone(self) -> "Circle":
        return Circle(
            center=self.center,
            radius=self.radius,
            style=self.style.clone(),
        )


@dataclass
class Rectangle:
    top_left: Point
    width: float
    height: float
    style: Style = field(default_factory=Style)

    def move(self, dx: float, dy: float) -> None:
        self.top_left = Point(self.top_left.x + dx, self.top_left.y + dy)

    def accept(self, visitor: ShapeVisitor) -> Any:
        return visitor.visit_rectangle(self)

    def clone(self) -> "Rectangle":
        return Rectangle(
            top_left=self.top_left,
            width=self.width,
            height=self.height,
            style=self.style.clone(),
        )


@dataclass
class TextLabel:
    position: Point
    text: str
    style: Style = field(default_factory=Style)

    def move(self, dx: float, dy: float) -> None:
        self.position = Point(self.position.x + dx, self.position.y + dy)

    def accept(self, visitor: ShapeVisitor) -> Any:
        return visitor.visit_text(self)

    def clone(self) -> "TextLabel":
        return TextLabel(
            position=self.position,
            text=self.text,
            style=self.style.clone(),
        )


Shape = Circle | Rectangle | TextLabel
