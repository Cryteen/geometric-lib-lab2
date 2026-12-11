"""60 проверок модулей Geometric Lib. Запуск: py test_geometry.py"""

import unittest

import circle
import rectangle
import square
import triangle


class CircleTestCase(unittest.TestCase):
    def test_area_radius_three(self):
        self.assertAlmostEqual(circle.area(3), 28.2743338823)

    def test_area_zero(self):
        self.assertEqual(circle.area(0), 0)

    def test_area_fraction(self):
        self.assertAlmostEqual(circle.area(0.5), 0.7853981634)

    def test_perimeter_radius_three(self):
        self.assertAlmostEqual(circle.perimeter(3), 18.8495559215)

    def test_perimeter_zero(self):
        self.assertEqual(circle.perimeter(0), 0)

    def test_perimeter_fraction(self):
        self.assertAlmostEqual(circle.perimeter(0.5), 3.1415926536)

    # Проверки аргументов и больших чисел
    def test_area_negative(self):
        with self.assertRaises(ValueError):
            circle.area(-5)

    def test_area_wrong_type(self):
        for value in ("5", True, None):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    circle.area(value)

    def test_area_non_finite(self):
        for value in (float("nan"), float("inf")):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    circle.area(value)

    def test_area_large(self):
        result = circle.area(10**50)
        self.assertAlmostEqual(result / 3.141592653589793e100, 1.0, places=12)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-5)

    def test_perimeter_wrong_type(self):
        for value in ("5", True, None):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    circle.perimeter(value)

    def test_perimeter_non_finite(self):
        for value in (float("nan"), float("inf")):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    circle.perimeter(value)

    def test_perimeter_large(self):
        result = circle.perimeter(10**50)
        self.assertAlmostEqual(result / 6.283185307179586e50, 1.0, places=12)


class RectangleTestCase(unittest.TestCase):
    def test_area_different_sides(self):
        self.assertEqual(rectangle.area(3, 4), 12)

    def test_area_zero(self):
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_area_square(self):
        self.assertEqual(rectangle.area(10, 10), 100)

    def test_perimeter_different_sides(self):
        self.assertEqual(rectangle.perimeter(3, 4), 14)

    def test_perimeter_zero_side(self):
        self.assertEqual(rectangle.perimeter(10, 0), 20)

    def test_perimeter_fraction(self):
        self.assertEqual(rectangle.perimeter(2.5, 4), 13)

    # Проверки аргументов и больших чисел
    def test_area_negative(self):
        for args in (
            (-5, 4),
            (3, -5),
        ):
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    rectangle.area(*args)

    def test_area_wrong_type(self):
        for args in (
            ("5", 4),
            (3, "5"),
            (True, 4),
            (3, True),
            (None, 4),
            (3, None),
        ):
            with self.subTest(args=args):
                with self.assertRaises(TypeError):
                    rectangle.area(*args)

    def test_area_non_finite(self):
        for args in (
            (float("nan"), 4),
            (3, float("nan")),
            (float("inf"), 4),
            (3, float("inf")),
        ):
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    rectangle.area(*args)

    def test_area_large(self):
        self.assertEqual(rectangle.area(10**100, 3), 3 * 10**100)

    def test_perimeter_negative(self):
        for args in (
            (-5, 4),
            (3, -5),
        ):
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    rectangle.perimeter(*args)

    def test_perimeter_wrong_type(self):
        for args in (
            ("5", 4),
            (3, "5"),
            (True, 4),
            (3, True),
            (None, 4),
            (3, None),
        ):
            with self.subTest(args=args):
                with self.assertRaises(TypeError):
                    rectangle.perimeter(*args)

    def test_perimeter_non_finite(self):
        for args in (
            (float("nan"), 4),
            (3, float("nan")),
            (float("inf"), 4),
            (3, float("inf")),
        ):
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    rectangle.perimeter(*args)

    def test_perimeter_large(self):
        self.assertEqual(rectangle.perimeter(10**100, 3), 2 * 10**100 + 6)


class SquareTestCase(unittest.TestCase):
    def test_area_positive(self):
        self.assertEqual(square.area(5), 25)

    def test_area_zero(self):
        self.assertEqual(square.area(0), 0)

    def test_area_fraction(self):
        self.assertEqual(square.area(2.5), 6.25)

    def test_perimeter_positive(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_perimeter_zero(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_perimeter_fraction(self):
        self.assertEqual(square.perimeter(2.5), 10)

    # Проверки аргументов и больших чисел
    def test_area_negative(self):
        with self.assertRaises(ValueError):
            square.area(-5)

    def test_area_wrong_type(self):
        for value in ("5", True, None):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    square.area(value)

    def test_area_non_finite(self):
        for value in (float("nan"), float("inf")):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    square.area(value)

    def test_area_large(self):
        self.assertEqual(square.area(10**100), 10**200)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            square.perimeter(-5)

    def test_perimeter_wrong_type(self):
        for value in ("5", True, None):
            with self.subTest(value=value):
                with self.assertRaises(TypeError):
                    square.perimeter(value)

    def test_perimeter_non_finite(self):
        for value in (float("nan"), float("inf")):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    square.perimeter(value)

    def test_perimeter_large(self):
        self.assertEqual(square.perimeter(10**100), 4 * 10**100)


class TriangleTestCase(unittest.TestCase):
    def test_area_positive(self):
        self.assertEqual(triangle.area(6, 4), 12)

    def test_area_zero_height(self):
        self.assertEqual(triangle.area(5, 0), 0)

    def test_area_odd_product(self):
        self.assertEqual(triangle.area(3, 5), 7.5)

    def test_perimeter_right_triangle(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_equilateral(self):
        self.assertEqual(triangle.perimeter(6, 6, 6), 18)

    def test_perimeter_fraction(self):
        self.assertEqual(triangle.perimeter(2.5, 3, 4), 9.5)

    # Проверки аргументов и больших чисел
    def test_area_negative(self):
        for args in (
            (-5, 4),
            (3, -5),
        ):
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    triangle.area(*args)

    def test_area_wrong_type(self):
        for args in (
            ("5", 4),
            (3, "5"),
            (True, 4),
            (3, True),
            (None, 4),
            (3, None),
        ):
            with self.subTest(args=args):
                with self.assertRaises(TypeError):
                    triangle.area(*args)

    def test_area_non_finite(self):
        for args in (
            (float("nan"), 4),
            (3, float("nan")),
            (float("inf"), 4),
            (3, float("inf")),
        ):
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    triangle.area(*args)

    def test_area_large(self):
        self.assertEqual(triangle.area(10**50, 2), 1e50)

    def test_perimeter_negative(self):
        for args in (
            (-5, 4, 5),
            (3, -5, 5),
            (3, 4, -5),
        ):
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    triangle.perimeter(*args)

    def test_perimeter_wrong_type(self):
        for args in (
            ("5", 4, 5),
            (3, "5", 5),
            (3, 4, "5"),
            (True, 4, 5),
            (3, True, 5),
            (3, 4, True),
            (None, 4, 5),
            (3, None, 5),
            (3, 4, None),
        ):
            with self.subTest(args=args):
                with self.assertRaises(TypeError):
                    triangle.perimeter(*args)

    def test_perimeter_non_finite(self):
        for args in (
            (float("nan"), 4, 5),
            (3, float("nan"), 5),
            (3, 4, float("nan")),
            (float("inf"), 4, 5),
            (3, float("inf"), 5),
            (3, 4, float("inf")),
        ):
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    triangle.perimeter(*args)

    def test_perimeter_large(self):
        self.assertEqual(triangle.perimeter(3 * 10**50, 4 * 10**50, 5 * 10**50), 12 * 10**50)

    def test_impossible_triangle(self):
        for sides in ((1, 2, 10), (10, 1, 2), (2, 10, 1)):
            with self.subTest(sides=sides):
                with self.assertRaises(ValueError):
                    triangle.perimeter(*sides)

    def test_degenerate_triangle(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(1, 2, 3)

    def test_zero_side(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(0, 3, 3)

    def test_near_boundary(self):
        self.assertAlmostEqual(triangle.perimeter(1, 2, 2.99), 5.99)


if __name__ == "__main__":
    unittest.main(verbosity=2)
