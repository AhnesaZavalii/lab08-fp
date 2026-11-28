# Лабораторна робота №8 — Алгебраїчні типи даних (Варіант 4)

## Опис моделі
Реалізовано алгебраїчний тип даних (ADT) для геометричних фігур у стилі функціонального програмування на Python:
- **Незмінні вузли (`@dataclass(frozen=True)`):** `Circle`, `Rectangle`, `Triangle` та рекурсивний вузол `Group`.
- **Об'єднання типів (`TypeAlias`, `Union`):** `Shape = Union[Circle, Rectangle, Triangle, Group]`.
- **Обмежений набір значень (`Literal`):** `Unit = Literal["mm", "cm", "m"]` для одиниць вимірювання з підтримкою конвертації.
- **Структурний контракт (`Protocol`):** `HasArea` для об'єктів із властивістю `area`.
- **Чисті функції з `match`/`case`:** `area()`, `perimeter()` (`evaluator.py`) та `render()` (`pretty.py`).

## Структура проєкту
```text
Lab_08/
├── main.py
├── app.py
├── model.py
├── evaluator.py
├── pretty.py
├── mypy.ini
├── requirements.txt
├── README.md
├── tests/
│   └── test_shapes.py
└── report/
```

## Встановлення залежностей
```bash
python -m pip install -r requirements.txt
```

## Запуск програми
```bash
python main.py
```

## Перевірка типів (mypy --strict)
```bash
mypy --strict .
```

## Запуск тестів (pytest)
```bash
python -m pytest -q
```
