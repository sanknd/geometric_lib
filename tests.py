import circle
import rectangle
import square
import triangle
import unittest


class CircleTests(unittest.TestCase):
    def test_area(self):
        self.assertAlmostEqual(circle.area(5), 78.53981633974483)

    def test_area_zero(self):
        self.assertEqual(circle.area(0), 0)

    def test_area_float(self):
        self.assertAlmostEqual(circle.area(2.5), 19.634954084936208)

    def test_area_big_numbers(self):
        self.assertAlmostEqual(circle.area(1000000), 3141592653589.793)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            circle.area(-5)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            circle.area("abc")

    def test_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(5), 31.41592653589793)

    def test_perimeter_zero(self):
        self.assertEqual(circle.perimeter(0), 0)

    def test_perimeter_big_numbers(self):
        self.assertAlmostEqual(circle.perimeter(1000000), 6283185.307179586)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-5)


class RectangleTests(unittest.TestCase):
    def test_area(self):
        self.assertEqual(rectangle.area(5, 10), 50)

    def test_area_zero(self):
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_area_big_numbers(self):
        self.assertEqual(rectangle.area(1000000000000000000, 1000000000000000000), 1000000000000000000000000000000000000)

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
        self.assertEqual(rectangle.perimeter(1000000000000000000, 1000000000000000000), 4000000000000000000)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            rectangle.perimeter(-5, -10)


class SquareTests(unittest.TestCase):
    def test_area(self):
        self.assertEqual(square.area(6), 36)

    def test_area_zero(self):
        self.assertEqual(square.area(0), 0)

    def test_area_big_number(self):
        self.assertEqual(square.area(1000000000000000), 1000000000000000000000000000000)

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
        self.assertEqual(square.perimeter(1000000000000000), 4000000000000000)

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
        self.assertAlmostEqual(triangle.area(1000000000000, 1000000000000), 500000000000000000000000)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            triangle.area(-10, 5)

    def test_area_string(self):
        with self.assertRaises(TypeError):
            triangle.area("a", 5)

    def test_perimeter(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_big_numbers(self):
        self.assertEqual(triangle.perimeter(1000000000000, 1000000000000, 1000000000000), 3000000000000)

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
