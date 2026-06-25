"""Tests for validators.collection_validators module."""

import pytest

from src.validators.collection_validators import is_non_empty, has_min_length, all_unique, all_of_type


class TestIsNonEmpty:
    def test_non_empty_list(self):
        assert is_non_empty([1, 2, 3]) is True

    def test_empty_list(self):
        assert is_non_empty([]) is False

    def test_non_empty_string(self):
        assert is_non_empty("hello") is True

    def test_empty_string(self):
        assert is_non_empty("") is False

    def test_non_empty_dict(self):
        assert is_non_empty({"a": 1}) is True


class TestHasMinLength:
    def test_meets_min(self):
        assert has_min_length([1, 2, 3], 3) is True

    def test_exceeds_min(self):
        assert has_min_length([1, 2, 3, 4], 2) is True

    def test_below_min(self):
        assert has_min_length([1], 3) is False

    def test_zero_min(self):
        assert has_min_length([], 0) is True

    def test_negative_min(self):
        with pytest.raises(ValueError, match="min_length cannot be negative"):
            has_min_length([1, 2], -1)


class TestAllUnique:
    def test_all_unique(self):
        assert all_unique([1, 2, 3, 4]) is True

    def test_has_duplicates(self):
        assert all_unique([1, 2, 2, 3]) is False

    def test_empty_list(self):
        assert all_unique([]) is True

    def test_single_element(self):
        assert all_unique([5]) is True

    def test_strings(self):
        assert all_unique(["a", "b", "c"]) is True

    def test_unhashable_elements(self):
        assert all_unique([[1, 2], [3, 4]]) is True

    def test_unhashable_duplicates(self):
        assert all_unique([[1, 2], [1, 2]]) is False


class TestAllOfType:
    def test_all_ints(self):
        assert all_of_type([1, 2, 3], int) is True

    def test_mixed_types(self):
        assert all_of_type([1, "two", 3], int) is False

    def test_all_strings(self):
        assert all_of_type(["a", "b", "c"], str) is True

    def test_empty_list(self):
        assert all_of_type([], int) is True

    def test_tuple_of_types(self):
        assert all_of_type([1, 2.0, 3], (int, float)) is True
