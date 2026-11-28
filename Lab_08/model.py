from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Protocol, TypeAlias, Union

Unit: TypeAlias = Literal["mm", "cm", "m"]


class ShapeError(ValueError):
    pass


class HasArea(Protocol):
    @property
    def area(self) -> float: ...


@dataclass(frozen=True)
class Circle:
    radius: float
    unit: Unit = "cm"

    def __post_init__(self) -> None:
        if self.radius <= 0:
            raise ShapeError(f"Circle radius must be positive, got: {self.radius}")


@dataclass(frozen=True)
class Rectangle:
    width: float
    height: float
    unit: Unit = "cm"

    def __post_init__(self) -> None:
        if self.width <= 0 or self.height <= 0:
            raise ShapeError(
                f"Rectangle sides must be positive, got: {self.width}, {self.height}"
            )


@dataclass(frozen=True)
class Triangle:
    a: float
    b: float
    c: float
    unit: Unit = "cm"

    def __post_init__(self) -> None:
        if self.a <= 0 or self.b <= 0 or self.c <= 0:
            raise ShapeError(
                f"Triangle sides must be positive, got: {self.a}, {self.b}, {self.c}"
            )
        if (
            self.a + self.b <= self.c
            or self.a + self.c <= self.b
            or self.b + self.c <= self.a
        ):
            raise ShapeError(
                f"Triangle inequality violated for sides: {self.a}, {self.b}, {self.c}"
            )


@dataclass(frozen=True)
class Group:
    name: str
    shapes: tuple[Shape, ...]
    unit: Unit = "cm"

    def __post_init__(self) -> None:
        if not self.name.strip():
            raise ShapeError("Group name cannot be empty")
        if not self.shapes:
            raise ShapeError("Group must contain at least one shape")


Shape: TypeAlias = Union[Circle, Rectangle, Triangle, Group]


@dataclass(frozen=True)
class MeasuredShape:
    label: str
    area: float
    perimeter: float
    unit: Unit
