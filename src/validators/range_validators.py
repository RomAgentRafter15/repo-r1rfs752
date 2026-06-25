"""Range validation utilities."""


def in_range(value, min_val, max_val, inclusive=True):
    """Check if a value is within a range.

    Args:
        value: The value to check.
        min_val: Minimum of range.
        max_val: Maximum of range.
        inclusive: Whether bounds are inclusive (default True).
    """
    if inclusive:
        return min_val <= value <= max_val
    return min_val < value < max_val


def is_positive(value):
    """Check if a value is positive (greater than zero)."""
    return value > 0


def is_non_negative(value):
    """Check if a value is non-negative (zero or greater)."""
    return value >= 0


def clamp(value, min_val, max_val):
    """Clamp a value to be within [min_val, max_val].

    Args:
        value: The value to clamp.
        min_val: Minimum bound.
        max_val: Maximum bound.

    Raises:
        ValueError: If min_val > max_val.
    """
    if min_val > max_val:
        raise ValueError("min_val cannot be greater than max_val")
    return max(min_val, min(value, max_val))
