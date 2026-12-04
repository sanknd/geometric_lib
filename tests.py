import circle
import rectangle
import square
import triangle
import math
import unittest


class CircleTests(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(circle.area(5), math.pi * 25)

    def test_area_zero(self):
        self.assertEqual(circle.area(0), 0)

    def test_area_float(self):
        self.assertAlmostEqual(circle.area(2.5), math.pi * 6.25)

    def test_area_big_numbers(self):
        self.assertAlmostEqual(circle.area(10**6), math.pi * 10**12)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            circle.area(-5)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            circle.area("abc")

    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(5), 2 * math.pi * 5)

    def test_perimeter_zero(self):
        self.assertEqual(circle.perimeter(0), 0)

    def test_perimeter_big_numbers(self):
        self.assertAlmostEqual(circle.perimeter(10**6), 2 * math.pi * 10**6)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-5)


class RectangleTests(unittest.TestCase):
    def test_area(self):
        self.assertEqual(rectangle.area(5, 10), 50)

    def test_area_zero(self):
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_area_big_numbers(self):
        self.assertEqual(rectangle.area(10**18, 10**18), 10**36)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            rectangle.area(-5, 10)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            rectangle.area("a", 5)

    def test_perimeter(self):
        self.assertEqual(rectangle.perimeter(5, 10), 30)

    def test_perimeter_zero(self):
        self.assertEqual(rectangle.perimeter(0, 0), 0)

    def test_perimeter_big_numbers(self):
        self.assertEqual(rectangle.perimeter(10**18, 10**18), 4 * 10**18)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            rectangle.perimeter(-5, -10)


class SquareTests(unittest.TestCase):
    def test_area(self):
        self.assertEqual(square.area(6), 36)

    def test_area_zero(self):
        self.assertEqual(square.area(0), 0)

    def test_area_big_number(self):
        self.assertEqual(square.area(10**15), 10**30)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            square.area(-4)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            square.area("abc")

    def test_perimeter(self):
        self.assertEqual(square.perimeter(6), 24)

    def test_perimeter_zero(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_perimeter_big_numbers(self):
        self.assertEqual(square.perimeter(10**15), 4 * 10**15)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            square.perimeter(-4)

    def test_perimeter_string(self):
        with self.assertRaises(TypeError):
            square.perimeter("a")


class TriangleTest(unittest.TestCase):
    def test_area(self):
        self.assertEqual(triangle.area(10, 5), 25)

    def test_area_zero(self):
        self.assertEqual(triangle.area(10, 0), 0)

    def test_area_big_numbers(self):
        self.assertEqual(triangle.area(10**12, 10**12), 5 * 10**23)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            triangle.area(-10, 5)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            triangle.area("a", 5)

    def test_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_big_numbers(self):
        self.assertEqual(triangle.perimeter(10**12, 10**12, 10**12), 3 * 10**12)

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
