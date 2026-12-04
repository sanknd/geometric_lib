import circle
import rectangle
import square
import triangle
import unittest


class CircleTests(unittest.TestCase):
    def test_area(self):
        res = circle.area(5)
        self.assertAlmostEqual(res, 78.53981633974483)

    def test_area_zero(self):
        res = circle.area(0)
        self.assertEqual(res, 0)

    def test_area_float(self):
        res = circle.area(2.5)
        self.assertAlmostEqual(res, 19.634954084936208)

    def test_area_big_numbers(self):
        res = circle.area(1000000)
        self.assertAlmostEqual(res, 3141592653589.793)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            circle.area(-5)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            circle.area("abc")

    def test_perimeter(self):
        res = circle.perimeter(5)
        self.assertAlmostEqual(res, 31.41592653589793)

    def test_perimeter_zero(self):
        res = circle.perimeter(0)
        self.assertEqual(res, 0)

    def test_perimeter_big_numbers(self):
        res = circle.perimeter(1000000)
        self.assertAlmostEqual(res, 6283185.307179586)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-5)


class RectangleTests(unittest.TestCase):
    def test_area(self):
        res = rectangle.area(5, 10)
        self.assertEqual(res, 50)

    def test_area_zero(self):
        res = rectangle.area(10, 0)
        self.assertEqual(res, 0)

    def test_area_big_numbers(self):
        res = rectangle.area(1000000000000000000, 1000000000000000000)
        self.assertEqual(res, 1000000000000000000000000000000000000)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            rectangle.area(-5, 10)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            rectangle.area("a", 5)

    def test_perimeter(self):
        res = rectangle.perimeter(5, 10)
        self.assertEqual(res, 30)

    def test_perimeter_zero(self):
        res = rectangle.perimeter(0, 0)
        self.assertEqual(res, 0)

    def test_perimeter_big_numbers(self):
        res = rectangle.perimeter(1000000000000000000, 1000000000000000000)
        self.assertEqual(res, 4000000000000000000)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            rectangle.perimeter(-5, -10)


class SquareTests(unittest.TestCase):
    def test_area(self):
        res = square.area(6)
        self.assertEqual(res, 36)

    def test_area_zero(self):
        res = square.area(0)
        self.assertEqual(res, 0)

    def test_area_big_number(self):
        res = square.area(1000000000000000)
        self.assertEqual(res, 1000000000000000000000000000000)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            square.area(-4)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            square.area("abc")

    def test_perimeter(self):
        res = square.perimeter(6)
        self.assertEqual(res, 24)

    def test_perimeter_zero(self):
        res = square.perimeter(0)
        self.assertEqual(res, 0)

    def test_perimeter_big_numbers(self):
        res = square.perimeter(1000000000000000)
        self.assertEqual(res, 4000000000000000)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            square.perimeter(-4)

    def test_perimeter_string(self):
        with self.assertRaises(TypeError):
            square.perimeter("a")


class TriangleTest(unittest.TestCase):
    def test_area(self):
        res = triangle.area(10, 5)
        self.assertEqual(res, 25)

    def test_area_zero(self):
        res = triangle.area(10, 0)
        self.assertEqual(res, 0)

    def test_area_big_numbers(self):
        res = triangle.area(1000000000000, 1000000000000)
        self.assertAlmostEqual(res, 500000000000000000000000)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            triangle.area(-10, 5)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            triangle.area("a", 5)

    def test_perimeter(self):
        res = triangle.perimeter(3, 4, 5)
        self.assertEqual(res, 12)

    def test_perimeter_big_numbers(self):
        res = triangle.perimeter(1000000000000, 1000000000000, 1000000000000)
        self.assertEqual(res, 3000000000000)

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
