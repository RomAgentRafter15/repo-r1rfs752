"""Type validation utilities."""


def is_integer(value):
    """Check if a value is an integer (not a bool)."""
    return isinstance(value, int) and not isinstance(value, bool)


def is_float(value):
    """Check if a value is a float."""
    return isinstance(value, float)


def is_numeric_string(value):
    """Check if a string represents a valid number."""
    if not isinstance(value, str):
        return False
    try:
        float(value)
        return True
    except ValueError:
        return False


def is_boolean_like(value):
    """Check if a value can be interpreted as boolean.

    Accepts: True, False, 0, 1, 'true', 'false', 'yes', 'no', '0', '1'
    """
    if isinstance(value, bool):
        return True
    if isinstance(value, int) and value in (0, 1):
        return True
    if isinstance(value, str) and value.lower() in (
        "true",
        "false",
        "yes",
        "no",
        "0",
        "1",
    ):
        return True
    return False
