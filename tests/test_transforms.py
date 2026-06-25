"""Tests for stringutils.transforms module."""

import pytest

from src.stringutils.transforms import reverse, capitalize_words, camel_to_snake, snake_to_camel


class TestReverse:
    def test_basic(self):
        assert reverse("hello") == "olleh"

    def test_empty_string(self):
        assert reverse("") == ""

    def test_palindrome(self):
        assert reverse("racecar") == "racecar"

    def test_single_char(self):
        assert reverse("a") == "a"

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            reverse(123)


class TestCapitalizeWords:
    def test_basic(self):
        assert capitalize_words("hello world") == "Hello World"

    def test_already_capitalized(self):
        assert capitalize_words("Hello World") == "Hello World"

    def test_single_word(self):
        assert capitalize_words("hello") == "Hello"

    def test_empty_string(self):
        assert capitalize_words("") == ""

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            capitalize_words(42)


class TestCamelToSnake:
    def test_basic(self):
        assert camel_to_snake("camelCase") == "camel_case"

    def test_multiple_words(self):
        assert camel_to_snake("thisIsATest") == "this_is_atest"

    def test_already_lowercase(self):
        assert camel_to_snake("simple") == "simple"

    def test_starts_with_upper(self):
        assert camel_to_snake("CamelCase") == "camel_case"

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            camel_to_snake(None)


class TestSnakeToCamel:
    def test_basic(self):
        assert snake_to_camel("snake_case") == "snakeCase"

    def test_multiple_words(self):
        assert snake_to_camel("this_is_a_test") == "thisIsATest"

    def test_single_word(self):
        assert snake_to_camel("simple") == "simple"

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            snake_to_camel(123)
