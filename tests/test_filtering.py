"""Tests for dataprocessing.filtering module."""

import pytest

from src.dataprocessing.filtering import filter_by_threshold, remove_duplicates, filter_none_values


class TestFilterByThreshold:
    def test_keep_above(self):
        assert filter_by_threshold([1, 5, 3, 8, 2], 3, keep="above") == [5, 8]

    def test_keep_below(self):
        assert filter_by_threshold([1, 5, 3, 8, 2], 3, keep="below") == [1, 2]

    def test_empty_list(self):
        assert filter_by_threshold([], 5, keep="above") == []

    def test_no_matches_above(self):
        assert filter_by_threshold([1, 2, 3], 10, keep="above") == []

    def test_invalid_keep(self):
        with pytest.raises(ValueError, match="keep must be 'above' or 'below'"):
            filter_by_threshold([1, 2, 3], 2, keep="equal")

    def test_threshold_boundary_excluded(self):
        assert filter_by_threshold([1, 2, 3, 4, 5], 3, keep="above") == [4, 5]


class TestRemoveDuplicates:
    def test_with_duplicates_ordered(self):
        assert remove_duplicates([1, 2, 2, 3, 3, 4]) == [1, 2, 3, 4]

    def test_no_duplicates(self):
        assert remove_duplicates([1, 2, 3]) == [1, 2, 3]

    def test_all_same(self):
        assert remove_duplicates([5, 5, 5]) == [5]

    def test_empty_list(self):
        assert remove_duplicates([]) == []

    def test_preserve_order(self):
        result = remove_duplicates([3, 1, 2, 1, 3], preserve_order=True)
        assert result == [3, 1, 2]

    def test_no_preserve_order(self):
        result = remove_duplicates([3, 1, 2, 1, 3], preserve_order=False)
        assert set(result) == {1, 2, 3}


class TestFilterNoneValues:
    def test_list_with_nones(self):
        assert filter_none_values([1, None, 2, None, 3]) == [1, 2, 3]

    def test_list_no_nones(self):
        assert filter_none_values([1, 2, 3]) == [1, 2, 3]

    def test_dict_with_nones(self):
        result = filter_none_values({"a": 1, "b": None, "c": 3})
        assert result == {"a": 1, "c": 3}

    def test_dict_no_nones(self):
        result = filter_none_values({"a": 1, "b": 2})
        assert result == {"a": 1, "b": 2}

    def test_empty_list(self):
        assert filter_none_values([]) == []

    def test_empty_dict(self):
        assert filter_none_values({}) == {}

    def test_invalid_type(self):
        with pytest.raises(TypeError):
            filter_none_values("string")
