from __future__ import annotations

import math
from collections.abc import Sequence

from model import Circle, Group, HasArea, MeasuredShape, Rectangle, Shape, Triangle, Unit

def _to_meters(unit: Unit) -> float:
    match unit:
        case "mm":
            return 0.001
        case "cm":
            return 0.01
        case "m":
            return 1.0

def _linear_factor(from_unit: Unit, to_unit: Unit) -> float:
    return _to_meters(from_unit) / _to_meters(to_unit)

def area(shape: Shape, target_unit: Unit | None = None) -> float:
    out_unit: Unit = target_unit if target_unit is not None else shape.unit

    match shape:
        case Circle(radius=r, unit=u):
            factor = _linear_factor(u, out_unit)
            return math.pi * (r * factor) ** 2
        case Rectangle(width=w, height=h, unit=u):
            factor = _linear_factor(u, out_unit)
            return (w * factor) * (h * factor)
        case Triangle(a=a, b=b, c=c, unit=u):
            factor = _linear_factor(u, out_unit)
            sa, sb, sc = a * factor, b * factor, c * factor
            s = (sa + sb + sc) / 2.0
            return math.sqrt(s * (s - sa) * (s - sb) * (s - sc))
        case Group(shapes=children):
            return sum(area(child, target_unit=out_unit) for child in children)

def perimeter(shape: Shape, target_unit: Unit | None = None) -> float:
    out_unit: Unit = target_unit if target_unit is not None else shape.unit

    match shape:
        case Circle(radius=r, unit=u):
            factor = _linear_factor(u, out_unit)
            return 2.0 * math.pi * r * factor
        case Rectangle(width=w, height=h, unit=u):
            factor = _linear_factor(u, out_unit)
            return 2.0 * (w + h) * factor
        case Triangle(a=a, b=b, c=c, unit=u):
            factor = _linear_factor(u, out_unit)
            return (a + b + c) * factor
        case Group(shapes=children):
            return sum(perimeter(child, target_unit=out_unit) for child in children)

def measure(shape: Shape, label: str, target_unit: Unit | None = None) -> MeasuredShape:
    out_unit: Unit = target_unit if target_unit is not None else shape.unit
    return MeasuredShape(
        label=label,
        area=area(shape, target_unit=out_unit),
        perimeter=perimeter(shape, target_unit=out_unit),
        unit=out_unit,
    )

def total_measured_area(items: Sequence[HasArea]) -> float:
    return sum(item.area for item in items)
