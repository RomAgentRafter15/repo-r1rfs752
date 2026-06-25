"""Tests for stringutils.validation module."""

import pytest

from src.stringutils.validation import is_email, is_palindrome, is_url, contains_digits


class TestIsEmail:
    def test_valid_email(self):
        assert is_email("user@example.com") is True

    def test_valid_email_with_dots(self):
        assert is_email("first.last@domain.co.uk") is True

    def test_missing_at(self):
        assert is_email("userexample.com") is False

    def test_missing_domain(self):
        assert is_email("user@") is False

    def test_empty_string(self):
        assert is_email("") is False

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            is_email(123)


class TestIsPalindrome:
    def test_simple_palindrome(self):
        assert is_palindrome("racecar") is True

    def test_not_palindrome(self):
        assert is_palindrome("hello") is False

    def test_with_spaces_and_punctuation(self):
        assert is_palindrome("A man, a plan, a canal: Panama") is True

    def test_case_insensitive(self):
        assert is_palindrome("RaceCar") is True

    def test_empty_string(self):
        assert is_palindrome("") is True

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            is_palindrome(None)


class TestIsUrl:
    def test_http_url(self):
        assert is_url("http://example.com") is True

    def test_https_url(self):
        assert is_url("https://example.com") is True

    def test_url_with_path(self):
        assert is_url("https://example.com/path/to/page") is True

    def test_no_scheme(self):
        assert is_url("example.com") is False

    def test_ftp_scheme(self):
        assert is_url("ftp://example.com") is False

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            is_url(42)


class TestContainsDigits:
    def test_has_digits(self):
        assert contains_digits("hello123") is True

    def test_no_digits(self):
        assert contains_digits("hello") is False

    def test_only_digits(self):
        assert contains_digits("123") is True

    def test_empty_string(self):
        assert contains_digits("") is False

    def test_non_string_raises(self):
        with pytest.raises(TypeError):
            contains_digits(None)
