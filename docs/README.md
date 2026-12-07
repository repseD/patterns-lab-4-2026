# Структурная диаграмма итогового решения

В проекте применены два шаблона:

- **Visitor** — операции над фигурами;
- **Prototype** — создание независимых копий фигур и шаблонов.

## Visitor

```mermaid
classDiagram
    class ShapeVisitor {
        <<abstract>>
        +visit_circle(Circle)
        +visit_rectangle(Rectangle)
        +visit_text(TextLabel)
    }

    class RenderVisitor {
        +visit_circle(Circle) str
        +visit_rectangle(Rectangle) str
        +visit_text(TextLabel) str
    }

    class ExportVisitor {
        +visit_circle(Circle) dict
        +visit_rectangle(Rectangle) dict
        +visit_text(TextLabel) dict
    }

    class StatsVisitor {
        +count_by_type: dict
        +total_area: float
        +visit_circle(Circle)
        +visit_rectangle(Rectangle)
        +visit_text(TextLabel)
    }

    class Circle {
        +center: Point
        +radius: float
        +style: Style
        +accept(visitor)
        +clone() Circle
    }

    class Rectangle {
        +top_left: Point
        +width: float
        +height: float
        +style: Style
        +accept(visitor)
        +clone() Rectangle
    }

    class TextLabel {
        +position: Point
        +text: str
        +style: Style
        +accept(visitor)
        +clone() TextLabel
    }

    class DrawingDocument {
        -shapes: list
        +add(shape)
        +remove(shape)
        +move_all(dx, dy)
        +accept(visitor)
        +duplicate(shape)
        +clone() DrawingDocument
    }

    ShapeVisitor <|-- RenderVisitor
    ShapeVisitor <|-- ExportVisitor
    ShapeVisitor <|-- StatsVisitor

    Circle ..> ShapeVisitor : accept → visit_circle
    Rectangle ..> ShapeVisitor : accept → visit_rectangle
    TextLabel ..> ShapeVisitor : accept → visit_text

    DrawingDocument o-- Circle
    DrawingDocument o-- Rectangle
    DrawingDocument o-- TextLabel
    DrawingDocument ..> ShapeVisitor : accept(visitor)
```

## Prototype

```mermaid
classDiagram
    class Style {
        +stroke: str
        +fill: str
        +stroke_width: float
        +font_family: str
        +clone() Style
    }

    class Circle {
        +center: Point
        +radius: float
        +style: Style
        +clone() Circle
    }

    class Rectangle {
        +top_left: Point
        +width: float
        +height: float
        +style: Style
        +clone() Rectangle
    }

    class TextLabel {
        +position: Point
        +text: str
        +style: Style
        +clone() TextLabel
    }

    class PrototypeRegistry {
        -prototypes: dict
        +register(name, prototype)
        +unregister(name)
        +create(name) Shape
    }

    class DrawingDocument {
        -shapes: list
        +duplicate(shape) Shape
        +clone() DrawingDocument
    }

    Circle ..> Style : clone
    Rectangle ..> Style : clone
    TextLabel ..> Style : clone

    PrototypeRegistry ..> Circle : create → clone
    PrototypeRegistry ..> Rectangle : create → clone
    PrototypeRegistry ..> TextLabel : create → clone

    DrawingDocument ..> Circle : duplicate / clone
    DrawingDocument ..> Rectangle : duplicate / clone
    DrawingDocument ..> TextLabel : duplicate / clone
```

## Совместное применение

```mermaid
flowchart LR
    P[Настроенный образец<br/>Prototype] -->|clone| C[Независимая копия]
    R[PrototypeRegistry] -->|create| C
    C -->|add| D[DrawingDocument]
    D -->|accept visitor| V[ShapeVisitor]
    V --> O[Render / Export / Stats]
```

## Пояснение

- `DrawingDocument` хранит фигуры и умеет обходить их.
- Каждая фигура реализует `accept(visitor)` для операций Visitor.
- Каждая фигура и `Style` реализуют `clone()` для копирования.
- `PrototypeRegistry` хранит именованные образцы и возвращает их копии.
- `DrawingDocument.duplicate()` добавляет копию фигуры, не зная её конкретного
  класса.
- `DrawingDocument.clone()` создаёт независимую копию всего документа.
- Копии, созданные через Prototype, остаются обычными фигурами и могут быть
  обработаны любым посетителем.

Диаграммы отражают итоговое решение лабораторной: **Visitor + Prototype**.
