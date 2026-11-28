from __future__ import annotations

from evaluator import area, perimeter
from model import Circle, Group, Rectangle, Shape, Triangle, Unit

def render(shape: Shape, indent: int = 0) -> str:
    pad = " " * indent
    match shape:
        case Circle(radius=r, unit=u):
            return f"{pad}Circle(r={r:g} {u})"
        case Rectangle(width=w, height=h, unit=u):
            return f"{pad}Rectangle({w:g} x {h:g} {u})"
        case Triangle(a=a, b=b, c=c, unit=u):
            return f"{pad}Triangle({a:g}, {b:g}, {c:g} {u})"
        case Group(name=name, shapes=children, unit=u):
            header = f"{pad}Group('{name}', unit={u}):"
            body = "\n".join(render(child, indent=indent + 2) for child in children)
            return f"{header}\n{body}"

def format_summary(shape: Shape, target_unit: Unit | None = None) -> str:
    out_unit: Unit = target_unit if target_unit is not None else shape.unit
    return (
        f"{render(shape)}\n"
        f"  Area:      {area(shape, out_unit):.2f} {out_unit}^2\n"
        f"  Perimeter: {perimeter(shape, out_unit):.2f} {out_unit}"
    )
