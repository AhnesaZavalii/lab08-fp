from __future__ import annotations

from evaluator import measure, total_measured_area
from model import Circle, Group, Rectangle, Triangle
from pretty import format_summary

def run() -> None:
    circle = Circle(radius=5.0, unit="cm")
    rect = Rectangle(width=40.0, height=60.0, unit="mm")
    tri = Triangle(a=3.0, b=4.0, c=5.0, unit="cm")

    inner_group = Group(name="Basic shapes", shapes=(circle, tri), unit="cm")
    scene = Group(name="Composition", shapes=(inner_group, rect), unit="cm")

    print("=== Individual Shapes ===")
    for shape in (circle, rect, tri):
        print(format_summary(shape))
        print()

    print("=== Nested Group (converted to cm) ===")
    print(format_summary(scene, target_unit="cm"))
    print()

    measured = [
        measure(circle, label="Circle", target_unit="cm"),
        measure(rect, label="Rectangle", target_unit="cm"),
        measure(tri, label="Triangle", target_unit="cm"),
    ]
    print("=== Protocol (HasArea) Check ===")
    for item in measured:
        print(f"- {item.label}: area = {item.area:.2f} {item.unit}^2")
    print(f"Total area: {total_measured_area(measured):.2f} cm^2")
