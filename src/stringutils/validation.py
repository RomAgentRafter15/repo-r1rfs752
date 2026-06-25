"""String validation utilities."""

import re


def is_email(s):
    """Check if a string is a valid email address format."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, s))


def is_palindrome(s):
    """Check if a string is a palindrome (ignoring case and non-alphanumeric)."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    cleaned = re.sub(r"[^a-zA-Z0-9]", "", s).lower()
    return cleaned == cleaned[::-1]


def is_url(s):
    """Check if a string is a valid URL format."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    pattern = r"^https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/[^\s]*)?$"
    return bool(re.match(pattern, s))


def contains_digits(s):
    """Check if a string contains any digits."""
    if not isinstance(s, str):
        raise TypeError("Input must be a string")
    return any(c.isdigit() for c in s)
