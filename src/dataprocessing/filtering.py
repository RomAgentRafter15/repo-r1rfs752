"""Data filtering utilities."""


def filter_by_threshold(data, threshold, keep="above"):
    """Filter numeric data by threshold.

    Args:
        data: List of numbers.
        threshold: Numeric threshold value.
        keep: 'above' to keep values above threshold, 'below' for below.

    Raises:
        ValueError: If keep is not 'above' or 'below'.
    """
    if keep not in ("above", "below"):
        raise ValueError("keep must be 'above' or 'below'")
    if keep == "above":
        return [x for x in data if x > threshold]
    return [x for x in data if x < threshold]


def remove_duplicates(data, preserve_order=True):
    """Remove duplicate values from a list.

    Args:
        data: Input list.
        preserve_order: If True, maintain original order.
    """
    if preserve_order:
        seen = set()
        result = []
        for item in data:
            if item not in seen:
                seen.add(item)
                result.append(item)
        return result
    return list(set(data))


def filter_none_values(data):
    """Remove None values from a list or dict.

    For lists, removes all None elements.
    For dicts, removes keys with None values.
    """
    if isinstance(data, dict):
        return {k: v for k, v in data.items() if v is not None}
    if isinstance(data, list):
        return [x for x in data if x is not None]
    raise TypeError("Input must be a list or dict")
