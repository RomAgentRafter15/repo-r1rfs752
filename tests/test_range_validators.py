"""Tests for validators.range_validators module."""

import pytest

from src.validators.range_validators import in_range, is_positive, is_non_negative, clamp


class TestInRange:
    def test_inclusive_in_range(self):
        assert in_range(5, 1, 10) is True

    def test_inclusive_at_min(self):
        assert in_range(1, 1, 10) is True

    def test_inclusive_at_max(self):
        assert in_range(10, 1, 10) is True

    def test_inclusive_out_of_range(self):
        assert in_range(11, 1, 10) is False

    def test_exclusive_in_range(self):
        assert in_range(5, 1, 10, inclusive=False) is True

    def test_exclusive_at_boundary(self):
        assert in_range(1, 1, 10, inclusive=False) is False

    def test_exclusive_at_max(self):
        assert in_range(10, 1, 10, inclusive=False) is False


class TestIsPositive:
    def test_positive(self):
        assert is_positive(5) is True

    def test_zero(self):
        assert is_positive(0) is False

    def test_negative(self):
        assert is_positive(-1) is False

    def test_float_positive(self):
        assert is_positive(0.001) is True


class TestIsNonNegative:
    def test_positive(self):
        assert is_non_negative(5) is True

    def test_zero(self):
        assert is_non_negative(0) is True

    def test_negative(self):
        assert is_non_negative(-1) is False


class TestClamp:
    def test_within_range(self):
        assert clamp(5, 0, 10) == 5

    def test_below_min(self):
        assert clamp(-5, 0, 10) == 0

    def test_above_max(self):
        assert clamp(15, 0, 10) == 10

    def test_at_min(self):
        assert clamp(0, 0, 10) == 0

    def test_at_max(self):
        assert clamp(10, 0, 10) == 10

    def test_invalid_range(self):
        with pytest.raises(ValueError, match="min_val cannot be greater than max_val"):
            clamp(5, 10, 0)
