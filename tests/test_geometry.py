"""Tests for mathlib.geometry module."""

import math

import pytest

from src.mathlib.geometry import circle_area, rectangle_area, triangle_area, sphere_volume


class TestCircleArea:
    def test_unit_circle(self):
        assert circle_area(1) == pytest.approx(math.pi)

    def test_radius_two(self):
        assert circle_area(2) == pytest.approx(4 * math.pi)

    def test_zero_radius(self):
        assert circle_area(0) == 0

    def test_negative_radius(self):
        with pytest.raises(ValueError, match="Radius cannot be negative"):
            circle_area(-1)


class TestRectangleArea:
    def test_square(self):
        assert rectangle_area(5, 5) == 25

    def test_rectangle(self):
        assert rectangle_area(3, 7) == 21

    def test_zero_dimension(self):
        assert rectangle_area(0, 5) == 0

    def test_negative_width(self):
        with pytest.raises(ValueError):
            rectangle_area(-1, 5)

    def test_negative_height(self):
        with pytest.raises(ValueError):
            rectangle_area(5, -1)


class TestTriangleArea:
    def test_basic(self):
        assert triangle_area(6, 4) == 12

    def test_zero_base(self):
        assert triangle_area(0, 5) == 0

    def test_negative_base(self):
        with pytest.raises(ValueError):
            triangle_area(-1, 5)

    def test_negative_height(self):
        with pytest.raises(ValueError):
            triangle_area(5, -1)


class TestSphereVolume:
    def test_unit_sphere(self):
        assert sphere_volume(1) == pytest.approx((4 / 3) * math.pi)

    def test_zero_radius(self):
        assert sphere_volume(0) == 0

    def test_negative_radius(self):
        with pytest.raises(ValueError, match="Radius cannot be negative"):
            sphere_volume(-1)
