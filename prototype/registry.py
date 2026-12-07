from __future__ import annotations

from models import Shape


class PrototypeRegistry:
    """
    Реестр именованных прототипов.

    register() сохраняет образец, create() возвращает его независимую копию.
    Реестр хранит собственную копию образца, чтобы изменения исходного
    объекта не влияли на шаблон.
    """

    def __init__(self) -> None:
        self._prototypes: dict[str, Shape] = {}

    def register(self, name: str, prototype: Shape) -> None:
        self._prototypes[name] = prototype.clone()

    def unregister(self, name: str) -> None:
        del self._prototypes[name]

    def create(self, name: str) -> Shape:
        try:
            prototype = self._prototypes[name]
        except KeyError as exc:
            raise KeyError(f"Unknown prototype: {name!r}") from exc
        return prototype.clone()
