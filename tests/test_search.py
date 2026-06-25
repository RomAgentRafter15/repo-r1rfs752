"""Tests for stringutils.search module."""

import pytest

from src.stringutils.search import find_all_occurrences, count_words, longest_word, most_common_word


class TestFindAllOccurrences:
    def test_multiple_occurrences(self):
        assert find_all_occurrences("abcabcabc", "abc") == [0, 3, 6]

    def test_overlapping(self):
        assert find_all_occurrences("aaa", "aa") == [0, 1]

    def test_no_occurrence(self):
        assert find_all_occurrences("hello", "xyz") == []

    def test_empty_substring(self):
        assert find_all_occurrences("hello", "") == []

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            find_all_occurrences(123, "a")

    def test_non_string_substring_raises(self):
        with pytest.raises(TypeError):
            find_all_occurrences("hello", 123)


class TestCountWords:
    def test_basic(self):
        assert count_words("hello world") == 2

    def test_multiple_spaces(self):
        assert count_words("hello   world") == 2

    def test_empty_string(self):
        assert count_words("") == 0

    def test_single_word(self):
        assert count_words("hello") == 1

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            count_words(None)


class TestLongestWord:
    def test_basic(self):
        assert longest_word("the quick brown fox") == "quick"

    def test_single_word(self):
        assert longest_word("hello") == "hello"

    def test_empty_string(self):
        assert longest_word("") is None

    def test_only_punctuation(self):
        assert longest_word("!@#$%") is None

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            longest_word(42)


class TestMostCommonWord:
    def test_basic(self):
        assert most_common_word("the cat and the dog") == "the"

    def test_case_insensitive(self):
        assert most_common_word("Hello hello HELLO") == "hello"

    def test_single_word(self):
        assert most_common_word("word") == "word"

    def test_empty_string(self):
        assert most_common_word("") is None

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            most_common_word(123)
