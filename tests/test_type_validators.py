"""Tests for validators.type_validators module."""

from src.validators.type_validators import is_integer, is_float, is_numeric_string, is_boolean_like


class TestIsInteger:
    def test_positive_int(self):
        assert is_integer(5) is True

    def test_negative_int(self):
        assert is_integer(-3) is True

    def test_zero(self):
        assert is_integer(0) is True

    def test_float_rejected(self):
        assert is_integer(3.14) is False

    def test_bool_rejected(self):
        assert is_integer(True) is False

    def test_string_rejected(self):
        assert is_integer("5") is False


class TestIsFloat:
    def test_positive_float(self):
        assert is_float(3.14) is True

    def test_negative_float(self):
        assert is_float(-2.5) is True

    def test_zero_float(self):
        assert is_float(0.0) is True

    def test_int_rejected(self):
        assert is_float(5) is False

    def test_string_rejected(self):
        assert is_float("3.14") is False


class TestIsNumericString:
    def test_integer_string(self):
        assert is_numeric_string("123") is True

    def test_float_string(self):
        assert is_numeric_string("3.14") is True

    def test_negative_string(self):
        assert is_numeric_string("-42") is True

    def test_non_numeric_string(self):
        assert is_numeric_string("abc") is False

    def test_empty_string(self):
        assert is_numeric_string("") is False

    def test_non_string_input(self):
        assert is_numeric_string(123) is False

    def test_scientific_notation(self):
        assert is_numeric_string("1e5") is True


class TestIsBooleanLike:
    def test_true(self):
        assert is_boolean_like(True) is True

    def test_false(self):
        assert is_boolean_like(False) is True

    def test_int_one(self):
        assert is_boolean_like(1) is True

    def test_int_zero(self):
        assert is_boolean_like(0) is True

    def test_string_true(self):
        assert is_boolean_like("true") is True

    def test_string_false(self):
        assert is_boolean_like("false") is True

    def test_string_yes(self):
        assert is_boolean_like("yes") is True

    def test_string_no(self):
        assert is_boolean_like("no") is True

    def test_other_int(self):
        assert is_boolean_like(2) is False

    def test_random_string(self):
        assert is_boolean_like("maybe") is False

    def test_none(self):
        assert is_boolean_like(None) is False
