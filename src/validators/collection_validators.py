"""Collection validation utilities."""


def is_non_empty(collection):
    """Check if a collection is non-empty."""
    return len(collection) > 0


def has_min_length(collection, min_length):
    """Check if a collection has at least min_length elements.

    Raises:
        ValueError: If min_length is negative.
    """
    if min_length < 0:
        raise ValueError("min_length cannot be negative")
    return len(collection) >= min_length


def all_unique(collection):
    """Check if all elements in a collection are unique."""
    try:
        return len(collection) == len(set(collection))
    except TypeError:
        seen = []
        for item in collection:
            if item in seen:
                return False
            seen.append(item)
        return True


def all_of_type(collection, expected_type):
    """Check if all elements in a collection are of the expected type.

    Args:
        collection: The collection to check.
        expected_type: The type or tuple of types to check against.
    """
    return all(isinstance(item, expected_type) for item in collection)
