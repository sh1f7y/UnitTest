import unittest

def area(a, b):
    """Возвращает площадь прямоугольника со сторонами a и b."""
    if a < 0 or b < 0:
        raise ValueError("Стороны не могут быть отрицательными")
    return a * b


def perimeter(a, b):
    """Возвращает периметр прямоугольника со сторонами a и b."""
    if a < 0 or b < 0:
        raise ValueError("Стороны не могут быть отрицательными")
    return 2 * (a + b)


class RectangleTestCase(unittest.TestCase):
    def test_area_zero_side(self):
        self.assertEqual(area(10, 0), 0)

    def test_area_square(self):
        self.assertEqual(area(10, 10), 100)

    def test_area_float(self):
        self.assertAlmostEqual(area(2.5, 0.2), 0.5)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            area(-1, 5)

    def test_perimeter_regular(self):
        self.assertEqual(perimeter(3, 4), 14)

    def test_perimeter_zero_side(self):
        self.assertEqual(perimeter(10, 0), 20)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            perimeter(5, -1)


if __name__ == "__main__":
    unittest.main()
