import math

from validation import validate_dimensions


def area(r):
    """
    Вычисляет площадь круга.
    Аргументы:
        r (int или float): радиус круга.
    Возвращает:
        float: площадь круга.
    Пример вызова:
        area(3)
        28.274333882308138
    """
    validate_dimensions(r)
    return math.pi * r * r


def perimeter(r):
    """
    Вычисляет длину окружности.
    Аргументы:
        r (int или float): радиус круга.
    Возвращает:
        float: длина окружности.
    Пример вызова:
        perimeter(3)
        18.84955592153876
    """
    validate_dimensions(r)
    return 2 * math.pi * r
