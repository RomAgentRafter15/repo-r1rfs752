"""Minimal tests for mathlib.statistics module."""

import pytest

from src.mathlib.statistics import mean, median


class TestMean:
    def test_simple_mean(self):
        assert mean([1, 2, 3, 4, 5]) == 3.0

    def test_empty_list(self):
        with pytest.raises(ValueError):
            mean([])


class TestMedian:
    def test_odd_list(self):
        assert median([1, 2, 3]) == 2

    def test_even_list(self):
        assert median([1, 2, 3, 4]) == 2.5
