from validation import validate_dimensions


def area(a):
    """
    Вычисляет площадь квадрата.
    Аргументы:
        a (int или float): сторона квадрата.
    Возвращает:
        int или float: площадь квадрата.
    Пример вызова:
        area(4)
        16
    """
    validate_dimensions(a)
    return a * a


def perimeter(a):
    """
    Вычисляет периметр квадрата.
    Аргументы:
        a (int или float): сторона квадрата.
    Возвращает:
        int или float: периметр квадрата.
    Пример вызова:
        perimeter(4)
        16
    """
    validate_dimensions(a)
    return 4 * a
