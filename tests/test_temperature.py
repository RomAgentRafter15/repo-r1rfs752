"""Tests for converters.temperature module."""

import pytest

from src.converters.temperature import (
    celsius_to_fahrenheit,
    fahrenheit_to_celsius,
    celsius_to_kelvin,
    kelvin_to_celsius,
)


class TestCelsiusToFahrenheit:
    def test_freezing_point(self):
        assert celsius_to_fahrenheit(0) == 32

    def test_boiling_point(self):
        assert celsius_to_fahrenheit(100) == 212

    def test_negative(self):
        assert celsius_to_fahrenheit(-40) == -40

    def test_body_temperature(self):
        assert celsius_to_fahrenheit(37) == pytest.approx(98.6)


class TestFahrenheitToCelsius:
    def test_freezing_point(self):
        assert fahrenheit_to_celsius(32) == 0

    def test_boiling_point(self):
        assert fahrenheit_to_celsius(212) == 100

    def test_negative(self):
        assert fahrenheit_to_celsius(-40) == -40


class TestCelsiusToKelvin:
    def test_absolute_zero(self):
        assert celsius_to_kelvin(-273.15) == pytest.approx(0)

    def test_freezing_point(self):
        assert celsius_to_kelvin(0) == pytest.approx(273.15)

    def test_below_absolute_zero(self):
        with pytest.raises(ValueError, match="Temperature cannot be below absolute zero"):
            celsius_to_kelvin(-300)


class TestKelvinToCelsius:
    def test_absolute_zero(self):
        assert kelvin_to_celsius(0) == pytest.approx(-273.15)

    def test_freezing_point(self):
        assert kelvin_to_celsius(273.15) == pytest.approx(0)

    def test_negative_kelvin(self):
        with pytest.raises(ValueError, match="Kelvin cannot be negative"):
            kelvin_to_celsius(-1)
