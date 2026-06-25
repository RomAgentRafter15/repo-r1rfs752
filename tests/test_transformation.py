"""Tests for dataprocessing.transformation module."""

import pytest

from src.dataprocessing.transformation import flatten, chunk_list, zip_dicts, transpose_matrix


class TestFlatten:
    def test_nested_lists(self):
        assert flatten([[1, 2], [3, 4], [5]]) == [1, 2, 3, 4, 5]

    def test_mixed_nesting(self):
        assert flatten([1, [2, 3], 4, [5, 6]]) == [1, 2, 3, 4, 5, 6]

    def test_no_nesting(self):
        assert flatten([1, 2, 3]) == [1, 2, 3]

    def test_empty_list(self):
        assert flatten([]) == []

    def test_empty_sublists(self):
        assert flatten([[], [], []]) == []


class TestChunkList:
    def test_even_chunks(self):
        assert chunk_list([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_uneven_chunks(self):
        assert chunk_list([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]

    def test_chunk_size_larger_than_list(self):
        assert chunk_list([1, 2], 5) == [[1, 2]]

    def test_chunk_size_one(self):
        assert chunk_list([1, 2, 3], 1) == [[1], [2], [3]]

    def test_empty_list(self):
        assert chunk_list([], 3) == []

    def test_invalid_chunk_size(self):
        with pytest.raises(ValueError, match="Chunk size must be at least 1"):
            chunk_list([1, 2, 3], 0)


class TestZipDicts:
    def test_overlapping_keys(self):
        result = zip_dicts({"a": 1, "b": 2}, {"a": 3, "b": 4})
        assert result == {"a": [1, 3], "b": [2, 4]}

    def test_non_overlapping_keys(self):
        result = zip_dicts({"a": 1}, {"b": 2})
        assert result == {"a": [1, None], "b": [None, 2]}

    def test_single_dict(self):
        result = zip_dicts({"a": 1, "b": 2})
        assert result == {"a": [1], "b": [2]}

    def test_empty_dicts(self):
        result = zip_dicts({}, {})
        assert result == {}

    def test_three_dicts(self):
        result = zip_dicts({"x": 1}, {"x": 2}, {"x": 3})
        assert result == {"x": [1, 2, 3]}


class TestTransposeMatrix:
    def test_square_matrix(self):
        matrix = [[1, 2], [3, 4]]
        assert transpose_matrix(matrix) == [[1, 3], [2, 4]]

    def test_rectangular_matrix(self):
        matrix = [[1, 2, 3], [4, 5, 6]]
        assert transpose_matrix(matrix) == [[1, 4], [2, 5], [3, 6]]

    def test_single_row(self):
        assert transpose_matrix([[1, 2, 3]]) == [[1], [2], [3]]

    def test_single_column(self):
        assert transpose_matrix([[1], [2], [3]]) == [[1, 2, 3]]

    def test_empty_matrix(self):
        with pytest.raises(ValueError, match="Matrix cannot be empty"):
            transpose_matrix([])

    def test_inconsistent_row_lengths(self):
        with pytest.raises(ValueError, match="All rows must have the same length"):
            transpose_matrix([[1, 2], [3]])
