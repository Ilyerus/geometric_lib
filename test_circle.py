import math
import unittest
from circle import area
from circle import perimeter


class CircleTestCase(unittest.TestCase):

    # Тесты на корректность работы

    def test_area_positive(self):
        res = area(4)
        self.assertAlmostEqual(res, 50.26548245743669)

    def test_area_unit(self):
        res = area(1)
        self.assertAlmostEqual(res, 3.141592653589793)

    def test_area_float(self):
        res = area(2.5)
        self.assertAlmostEqual(res, 19.634954084936208)

    def test_perimeter_positive(self):
        res = perimeter(3)
        self.assertAlmostEqual(res, 18.84955592153876)

    def test_perimeter_unit(self):
        res = perimeter(1)
        self.assertAlmostEqual(res, 6.283185307179586)

    def test_perimeter_float(self):
        res = perimeter(2.5)
        self.assertAlmostEqual(res, 15.707963267948966)

    # Тесты на недопустимые значения

    def test_area_zero_radius_raises(self):
        with self.assertRaises(ValueError):
            area(0)

    def test_area_negative_radius_raises(self):
        with self.assertRaises(ValueError):
            area(-1)

    def test_perimeter_zero_radius_raises(self):
        with self.assertRaises(ValueError):
            perimeter(0)

    def test_perimeter_negative_radius_raises(self):
        with self.assertRaises(ValueError):
            perimeter(-1)

    # Тесты на строки

    def test_area_string_raises(self):
        with self.assertRaises(TypeError):
            area("1")

    def test_perimeter_string_raises(self):
        with self.assertRaises(TypeError):
            perimeter("1")