from validation import validate_dimensions


def area(a, h):
    """
    Вычисляет площадь треугольника по основанию и высоте.
    Аргументы:
        a (int или float): основание треугольника.
        h (int или float): высота, проведённая к основанию.
    Возвращает:
        float: площадь треугольника.
    Пример вызова:
        area(6, 4)
        12.0
    """
    validate_dimensions(a, h)
    return a * h / 2


def perimeter(a, b, c):
    """
    Вычисляет периметр треугольника.
    Аргументы:
        a (int или float): первая сторона.
        b (int или float): вторая сторона.
        c (int или float): третья сторона.
    Возвращает:
        int или float: периметр треугольника.
    Пример вызова:
        perimeter(3, 4, 5)
        12
    """
    validate_dimensions(a, b, c)
    x, y, z = sorted((a, b, c))
    if x + y <= z:
        raise ValueError("Сумма двух меньших сторон должна быть больше третьей")
    return a + b + c
