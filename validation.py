import math


def validate_dimensions(*values):
    for value in values:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("Размер должен быть числом типа int или float")
        if isinstance(value, float) and not math.isfinite(value):
            raise ValueError("Размер должен быть конечным числом")
        if value < 0:
            raise ValueError("Размер не может быть отрицательным")
