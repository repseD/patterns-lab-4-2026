import pytest

from document import DrawingDocument
from models import Circle, Point, Rectangle, Style, TextLabel
from prototype import PrototypeRegistry


def make_circle() -> Circle:
    return Circle(Point(1, 2), 3, Style(fill="red"))


def make_rectangle() -> Rectangle:
    return Rectangle(Point(4, 5), 6, 7, Style(fill="blue"))


def make_text() -> TextLabel:
    return TextLabel(Point(8, 9), "hello", Style(font_family="serif"))


def test_style_clone_is_independent() -> None:
    style = Style(fill="red")
    copy = style.clone()

    assert copy == style
    assert copy is not style

    copy.fill = "blue"
    assert style.fill == "red"


@pytest.mark.parametrize("factory", [make_circle, make_rectangle, make_text])
def test_shape_clone_is_equal_but_independent(factory) -> None:
    original = factory()
    copy = original.clone()

    assert copy == original
    assert copy is not original
    assert copy.style is not original.style

    copy.style.fill = "orange"
    assert original.style.fill != "orange"


def test_document_duplicate_adds_independent_copy() -> None:
    document = DrawingDocument()
    original = make_circle()
    document.add(original)

    copy = document.duplicate(original)

    assert document.shapes() == (original, copy)
    assert copy is not original
    assert copy.style is not original.style

    copy.move(10, 0)
    assert original.center == Point(1, 2)
    assert copy.center == Point(11, 2)


def test_document_clone_is_independent() -> None:
    document = DrawingDocument()
    circle = make_circle()
    document.add(circle)

    copy = document.clone()
    copied_circle = copy.shapes()[0]

    assert copy is not document
    assert copied_circle is not circle
    assert copied_circle.style is not circle.style

    copy.move_all(5, 5)
    assert circle.center == Point(1, 2)
    assert copied_circle.center == Point(6, 7)


def test_registry_create_returns_independent_copies() -> None:
    registry = PrototypeRegistry()
    registry.register("circle", make_circle())

    first = registry.create("circle")
    second = registry.create("circle")

    assert first is not second
    assert first.style is not second.style

    first.style.fill = "blue"
    assert second.style.fill == "red"


def test_registry_is_isolated_from_source_object() -> None:
    source = make_circle()
    registry = PrototypeRegistry()
    registry.register("circle", source)

    source.style.fill = "blue"
    created = registry.create("circle")

    assert created.style.fill == "red"


def test_registry_unregister_removes_prototype() -> None:
    registry = PrototypeRegistry()
    registry.register("circle", make_circle())
    registry.unregister("circle")

    with pytest.raises(KeyError):
        registry.create("circle")


def test_registry_unknown_name_raises_key_error() -> None:
    registry = PrototypeRegistry()

    with pytest.raises(KeyError):
        registry.create("missing")
