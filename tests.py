import circle
import rectangle
import square
import triangle
import math
import unittest


class CircleTests(unittest.TestCase):
    def test_area(self):
        area = circle.area(5)
        len = math.pi * 25
        self.assertAlmostEqual(area, len)

    def test_area_zero(self):
        area = circle.area(0)
        self.assertEqual(area, 0)

    def test_area_float(self):
        area = circle.area(2.5)
        len = math.pi * 6.25
        self.assertAlmostEqual(area, len)

    def test_area_big_numbers(self):
        area = circle.area(10**6)
        len = math.pi * 10**12
        self.assertAlmostEqual(area, len)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            circle.area(-5)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            circle.area("abc")

    def test_perimeter(self):
        perimeter = circle.perimeter(5)
        len = 2 * math.pi * 5
        self.assertAlmostEqual(perimeter, len)

    def test_perimeter_zero(self):
        perimeter = circle.perimeter(0)
        self.assertEqual(perimeter, 0)

    def test_perimeter_big_numbers(self):
        perimeter = circle.perimeter(10**6)
        len = 2 * math.pi * 10**6
        self.assertAlmostEqual(perimeter, len)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-5)


class RectangleTests(unittest.TestCase):
    def test_area(self):
        area = rectangle.area(5, 10)
        self.assertEqual(area, 50)

    def test_area_zero(self):
        area = rectangle.area(10, 0)
        self.assertEqual(area, 0)

    def test_area_big_numbers(self):
        area = rectangle.area(10**18, 10**18)
        expected = 10**36
        self.assertEqual(area, expected)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            rectangle.area(-5, 10)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            rectangle.area("a", 5)

    def test_perimeter(self):
        perimeter = rectangle.perimeter(5, 10)
        self.assertEqual(perimeter, 30)

    def test_perimeter_zero(self):
        perimeter = rectangle.perimeter(0, 0)
        self.assertEqual(perimeter, 0)

    def test_perimeter_big_numbers(self):
        perimeter = rectangle.perimeter(10**18, 10**18)
        expected = 4 * 10**18
        self.assertEqual(perimeter, expected)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            rectangle.perimeter(-5, -10)


class SquareTests(unittest.TestCase):
    def test_area(self):
        area = square.area(6)
        self.assertEqual(area, 36)

    def test_area_zero(self):
        area = square.area(0)
        self.assertEqual(area, 0)

    def test_area_big_number(self):
        area = square.area(10**15)
        expected = 10**30
        self.assertEqual(area, expected)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            square.area(-4)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            square.area("abc")

    def test_perimeter(self):
        perimeter = square.perimeter(6)
        self.assertEqual(perimeter, 24)

    def test_perimeter_zero(self):
        perimeter = square.perimeter(0)
        self.assertEqual(perimeter, 0)

    def test_perimeter_big_numbers(self):
        perimeter = square.perimeter(10**15)
        expected = 4 * 10**15
        self.assertEqual(perimeter, expected)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            square.perimeter(-4)

    def test_perimeter_string(self):
        with self.assertRaises(TypeError):
            square.perimeter("a")


class TriangleTest(unittest.TestCase):
    def test_area(self):
        area = triangle.area(10, 5)
        self.assertEqual(area, 25)

    def test_area_zero(self):
        area = triangle.area(10, 0)
        self.assertEqual(area, 0)

    def test_area_big_numbers(self):
        area = triangle.area(10**12, 10**12)
        expected = 5 * 10**23
        self.assertAlmostEqual(area, expected)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            triangle.area(-10, 5)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            triangle.area("a", 5)

    def test_perimeter(self):
        perimeter = triangle.perimeter(3, 4, 5)
        self.assertEqual(perimeter, 12)

    def test_perimeter_big_numbers(self):
        perimeter = triangle.perimeter(10**12, 10**12, 10**12)
        expected = 3 * 10**12
        self.assertEqual(perimeter, expected)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(-3, 4, 5)

    def test_perimeter_string(self):
        with self.assertRaises(TypeError):
            triangle.perimeter("aaa", "bbb", "ccc")

    def test_invalid_triangle(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(1, 2, 10)


if __name__ == '__main__':
    unittest.main()
