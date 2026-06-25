"""Tests for converters.distance module."""

import pytest

from src.converters.distance import meters_to_feet, feet_to_meters, km_to_miles, miles_to_km


class TestMetersToFeet:
    def test_one_meter(self):
        assert meters_to_feet(1) == pytest.approx(3.28084)

    def test_zero(self):
        assert meters_to_feet(0) == 0

    def test_large_value(self):
        assert meters_to_feet(100) == pytest.approx(328.084)


class TestFeetToMeters:
    def test_one_foot(self):
        assert feet_to_meters(1) == pytest.approx(0.3048, rel=1e-3)

    def test_zero(self):
        assert feet_to_meters(0) == 0

    def test_roundtrip(self):
        original = 50
        assert feet_to_meters(meters_to_feet(original)) == pytest.approx(original)


class TestKmToMiles:
    def test_one_km(self):
        assert km_to_miles(1) == pytest.approx(0.621371)

    def test_zero(self):
        assert km_to_miles(0) == 0

    def test_marathon(self):
        assert km_to_miles(42.195) == pytest.approx(26.219, rel=1e-3)


class TestMilesToKm:
    def test_one_mile(self):
        assert miles_to_km(1) == pytest.approx(1.60934, rel=1e-3)

    def test_zero(self):
        assert miles_to_km(0) == 0

    def test_roundtrip(self):
        original = 10
        assert miles_to_km(km_to_miles(original)) == pytest.approx(original)
