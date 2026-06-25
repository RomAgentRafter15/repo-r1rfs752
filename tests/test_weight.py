"""Tests for converters.weight module."""

import pytest

from src.converters.weight import kg_to_pounds, pounds_to_kg, grams_to_ounces, ounces_to_grams


class TestKgToPounds:
    def test_one_kg(self):
        assert kg_to_pounds(1) == pytest.approx(2.20462)

    def test_zero(self):
        assert kg_to_pounds(0) == 0

    def test_large_value(self):
        assert kg_to_pounds(100) == pytest.approx(220.462)


class TestPoundsToKg:
    def test_one_pound(self):
        assert pounds_to_kg(1) == pytest.approx(0.4536, rel=1e-3)

    def test_zero(self):
        assert pounds_to_kg(0) == 0

    def test_roundtrip(self):
        original = 75
        assert pounds_to_kg(kg_to_pounds(original)) == pytest.approx(original)


class TestGramsToOunces:
    def test_one_gram(self):
        assert grams_to_ounces(1) == pytest.approx(0.035274)

    def test_zero(self):
        assert grams_to_ounces(0) == 0

    def test_one_kg(self):
        assert grams_to_ounces(1000) == pytest.approx(35.274)


class TestOuncesToGrams:
    def test_one_ounce(self):
        assert ounces_to_grams(1) == pytest.approx(28.3495, rel=1e-3)

    def test_zero(self):
        assert ounces_to_grams(0) == 0

    def test_roundtrip(self):
        original = 500
        assert ounces_to_grams(grams_to_ounces(original)) == pytest.approx(original)
