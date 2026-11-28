from __future__ import annotations

import math
from collections.abc import Callable
from dataclasses import FrozenInstanceError

import pytest

from evaluator import area, measure, perimeter, total_measured_area
from model import Circle, Group, Rectangle, ShapeError, Triangle
from pretty import render

def test_circle_area_and_perimeter() -> None:
    c = Circle(radius=3.0, unit="cm")
    assert math.isclose(area(c), math.pi * 9.0)
    assert math.isclose(perimeter(c), 2.0 * math.pi * 3.0)


def test_rectangle_area_and_perimeter() -> None:
    r = Rectangle(width=4.0, height=5.0, unit="m")
    assert math.isclose(area(r), 20.0)
    assert math.isclose(perimeter(r), 18.0)

def test_triangle_area_and_perimeter() -> None:
    t = Triangle(a=3.0, b=4.0, c=5.0, unit="cm")
    assert math.isclose(area(t), 6.0)
    assert math.isclose(perimeter(t), 12.0)

def test_unit_conversion() -> None:
    r = Rectangle(width=100.0, height=200.0, unit="mm")
    assert math.isclose(area(r, target_unit="cm"), 200.0)
    assert math.isclose(perimeter(r, target_unit="cm"), 60.0)
    assert math.isclose(area(r, target_unit="m"), 0.02)

def test_nested_group_recursive_adt() -> None:
    inner = Group(
        name="Inner",
        shapes=(
            Rectangle(width=2.0, height=3.0, unit="cm"),
            Triangle(a=3.0, b=4.0, c=5.0, unit="cm"),
        ),
        unit="cm",
    )
    outer = Group(
        name="Outer",
        shapes=(
            inner,
            Rectangle(width=10.0, height=20.0, unit="mm"),
        ),
        unit="cm",
    )
    assert math.isclose(area(outer), 14.0)
    assert math.isclose(perimeter(outer), 28.0)

def test_render_simple_and_nested() -> None:
    assert render(Circle(radius=2.5, unit="cm")) == "Circle(r=2.5 cm)"
    group = Group(
        name="Scene",
        shapes=(
            Rectangle(width=2.0, height=4.0, unit="cm"),
            Triangle(a=3.0, b=4.0, c=5.0, unit="cm"),
        ),
        unit="cm",
    )
    expected = (
        "Group('Scene', unit=cm):\n"
        "  Rectangle(2 x 4 cm)\n"
        "  Triangle(3, 4, 5 cm)"
    )
    assert render(group) == expected

def test_protocol_has_area_structural_typing() -> None:
    class CustomPlot:
        @property
        def area(self) -> float:
            return 15.5

    m1 = measure(Rectangle(width=2.0, height=5.0, unit="cm"), label="Rect")
    total = total_measured_area([m1, CustomPlot()])
    assert math.isclose(total, 25.5)

def test_immutability_of_adt_nodes() -> None:
    c = Circle(radius=5.0, unit="cm")
    with pytest.raises(FrozenInstanceError):
        setattr(c, "radius", 10.0)

@pytest.mark.parametrize(
    "bad_call",
    [
        lambda: Circle(radius=0.0),
        lambda: Circle(radius=-3.0),
        lambda: Rectangle(width=-1.0, height=4.0),
        lambda: Rectangle(width=2.0, height=0.0),
        lambda: Triangle(a=1.0, b=2.0, c=10.0),
        lambda: Triangle(a=-3.0, b=4.0, c=5.0),
        lambda: Group(name="", shapes=(Circle(1.0),)),
        lambda: Group(name="Empty", shapes=()),
    ],
)
def test_invalid_shapes_raise_error(bad_call: Callable[[], object]) -> None:
    with pytest.raises(ShapeError):
        bad_call()