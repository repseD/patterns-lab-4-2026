from document import DrawingDocument
from legacy import export_to_dict, render_text
from models import Circle, Point, Rectangle, Style, TextLabel
from prototype import PrototypeRegistry
from visitors.export import ExportVisitor
from visitors.render import RenderVisitor
from visitors.stats import StatsVisitor


def build_demo_document() -> DrawingDocument:
    document = DrawingDocument()

    style_1 = Style(stroke="navy", fill="lightblue", stroke_width=2)
    style_2 = Style(stroke="navy", fill="lightblue", stroke_width=2)

    document.add(Circle(Point(10, 10), 5, style_1))
    document.add(Rectangle(Point(20, 15), 30, 10, style_2))
    document.add(TextLabel(Point(5, 40), "Design Patterns", Style(font_family="serif")))

    return document


def main() -> None:
    document = build_demo_document()
    render = RenderVisitor()
    export = ExportVisitor()
    stats = StatsVisitor()

    print("TEXT RENDER")
    print("\n".join(document.accept(render)))
    print()
    print("DICT EXPORT")
    for item in document.accept(export):
        print(item)
    print()
    print("STATS")
    document.accept(stats)
    print(f"count_by_type = {stats.count_by_type}")
    print(f"total_area = {stats.total_area:.2f}")

    print()
    print("PROTOTYPE: SHAPE CLONE")
    original = Circle(Point(0, 0), 4, Style(fill="green"))
    copy = original.clone()
    copy.move(10, 0)
    copy.style.fill = "orange"

    print("original:", original.accept(render))
    print("copy:    ", copy.accept(render))

    print()
    print("PROTOTYPE: REGISTRY")
    registry = PrototypeRegistry()
    registry.register(
        "warning",
        TextLabel(
            position=Point(0, 0),
            text="Warning",
            style=Style(fill="red", font_family="serif"),
        ),
    )

    label_1 = registry.create("warning")
    label_2 = registry.create("warning")
    label_1.move(10, 20)
    label_1.style.fill = "orange"

    print("copy 1:  ", label_1.accept(render))
    print("copy 2:  ", label_2.accept(render))
    print("copy 1 fill:", label_1.style.fill)
    print("copy 2 fill:", label_2.style.fill)

    print()
    print("PROTOTYPE: DOCUMENT CLONE")
    document_copy = document.clone()
    document_copy.move_all(100, 100)

    print("original first:", document.shapes()[0].accept(render))
    print("copy first:    ", document_copy.shapes()[0].accept(render))

    print()
    print("LEGACY COMPATIBILITY")
    print(render_text(document.shapes()))
    print(export_to_dict(document.shapes()))


if __name__ == "__main__":
    main()
