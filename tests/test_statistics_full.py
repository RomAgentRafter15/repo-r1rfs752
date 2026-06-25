"""Comprehensive tests for mathlib.statistics module."""

import pytest

from src.mathlib.statistics import mean, median, mode, standard_deviation


class TestMode:
    def test_single_mode(self):
        assert mode([1, 2, 2, 3]) == 2

    def test_multiple_modes(self):
        result = mode([1, 1, 2, 2, 3])
        assert set(result) == {1, 2}

    def test_all_same(self):
        assert mode([5, 5, 5]) == 5

    def test_empty_list(self):
        with pytest.raises(ValueError, match="Cannot calculate mode of empty list"):
            mode([])

    def test_single_element(self):
        assert mode([7]) == 7


class TestStandardDeviation:
    def test_uniform_values(self):
        assert standard_deviation([5, 5, 5, 5]) == 0

    def test_known_values(self):
        result = standard_deviation([2, 4, 4, 4, 5, 5, 7, 9])
        assert result == pytest.approx(2.0, abs=0.01)

    def test_single_value(self):
        assert standard_deviation([3]) == 0

    def test_empty_list(self):
        with pytest.raises(ValueError):
            standard_deviation([])

    def test_two_values(self):
        result = standard_deviation([0, 10])
        assert result == pytest.approx(5.0)


class TestMedianEdgeCases:
    def test_single_element(self):
        assert median([5]) == 5

    def test_unsorted_input(self):
        assert median([3, 1, 2]) == 2

    def test_negative_numbers(self):
        assert median([-5, -1, -3]) == -3

    def test_empty_list(self):
        with pytest.raises(ValueError):
            median([])


class TestMeanEdgeCases:
    def test_single_element(self):
        assert mean([42]) == 42

    def test_negative_numbers(self):
        assert mean([-1, -2, -3]) == -2

    def test_floats(self):
        assert mean([1.5, 2.5, 3.0]) == pytest.approx(2.333, abs=0.01)
