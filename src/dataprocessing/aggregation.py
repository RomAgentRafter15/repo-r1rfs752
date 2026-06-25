"""Data aggregation utilities."""

from collections import defaultdict


def group_by(items, key_func):
    """Group items by a key function.

    Args:
        items: Iterable of items.
        key_func: Function to extract the grouping key.

    Returns:
        Dict mapping keys to lists of items.
    """
    groups = defaultdict(list)
    for item in items:
        groups[key_func(item)].append(item)
    return dict(groups)


def sum_by_key(items, key_func, value_func):
    """Sum values grouped by key.

    Args:
        items: Iterable of items.
        key_func: Function to extract the grouping key.
        value_func: Function to extract the numeric value.

    Returns:
        Dict mapping keys to summed values.
    """
    result = defaultdict(float)
    for item in items:
        result[key_func(item)] += value_func(item)
    return dict(result)


def average_by_key(items, key_func, value_func):
    """Calculate average values grouped by key.

    Args:
        items: Iterable of items.
        key_func: Function to extract the grouping key.
        value_func: Function to extract the numeric value.

    Returns:
        Dict mapping keys to average values.
    """
    sums = defaultdict(float)
    counts = defaultdict(int)
    for item in items:
        key = key_func(item)
        sums[key] += value_func(item)
        counts[key] += 1
    return {k: sums[k] / counts[k] for k in sums}
