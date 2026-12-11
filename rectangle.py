from validation import validate_dimensions


def area(a, b):
    """
    Вычисляет площадь прямоугольника.
    Аргументы:
        a (int или float): длина прямоугольника.
        b (int или float): ширина прямоугольника.
    Возвращает:
        int или float: площадь прямоугольника.
    Пример вызова:
        area(4, 5)
        20
    """
    validate_dimensions(a, b)
    return a * b


def perimeter(a, b):
    """
    Вычисляет периметр прямоугольника.
    Аргументы:
        a (int или float): длина прямоугольника.
        b (int или float): ширина прямоугольника.
    Возвращает:
        int или float: периметр прямоугольника.
    Пример вызова:
        perimeter(4, 5)
        18
    """
    validate_dimensions(a, b)
    return 2 * (a + b)
