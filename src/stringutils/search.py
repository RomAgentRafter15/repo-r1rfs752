"""String search and analysis utilities."""

import re
from collections import Counter


def find_all_occurrences(text, substring):
    """Find all starting indices of substring in text."""
    if not isinstance(text, str) or not isinstance(substring, str):
        raise TypeError("Both arguments must be strings")
    if not substring:
        return []
    indices = []
    start = 0
    while True:
        index = text.find(substring, start)
        if index == -1:
            break
        indices.append(index)
        start = index + 1
    return indices


def count_words(text):
    """Count the number of words in text."""
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    words = text.split()
    return len(words)


def longest_word(text):
    """Find the longest word in text.

    Returns None if text is empty or contains no words.
    """
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    words = re.findall(r"[a-zA-Z]+", text)
    if not words:
        return None
    return max(words, key=len)


def most_common_word(text):
    """Find the most common word in text (case-insensitive).

    Returns None if text is empty or contains no words.
    """
    if not isinstance(text, str):
        raise TypeError("Input must be a string")
    words = re.findall(r"[a-zA-Z]+", text.lower())
    if not words:
        return None
    counter = Counter(words)
    return counter.most_common(1)[0][0]
