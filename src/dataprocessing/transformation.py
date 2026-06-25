"""Data transformation utilities."""


def flatten(nested_list):
    """Flatten a nested list one level deep.

    Args:
        nested_list: List potentially containing sublists.

    Returns:
        Flattened list.
    """
    result = []
    for item in nested_list:
        if isinstance(item, list):
            result.extend(item)
        else:
            result.append(item)
    return result


def chunk_list(data, chunk_size):
    """Split a list into chunks of specified size.

    Args:
        data: Input list.
        chunk_size: Size of each chunk.

    Raises:
        ValueError: If chunk_size is less than 1.
    """
    if chunk_size < 1:
        raise ValueError("Chunk size must be at least 1")
    return [data[i : i + chunk_size] for i in range(0, len(data), chunk_size)]


def zip_dicts(*dicts):
    """Merge multiple dicts, combining values into lists for shared keys.

    Args:
        *dicts: Variable number of dictionaries.

    Returns:
        Dict with lists of values for each key.
    """
    result = {}
    all_keys = set()
    for d in dicts:
        all_keys.update(d.keys())
    for key in all_keys:
        result[key] = [d.get(key) for d in dicts]
    return result


def transpose_matrix(matrix):
    """Transpose a 2D matrix (list of lists).

    Args:
        matrix: List of lists (rows).

    Returns:
        Transposed matrix.

    Raises:
        ValueError: If matrix is empty or rows have inconsistent lengths.
    """
    if not matrix:
        raise ValueError("Matrix cannot be empty")
    row_len = len(matrix[0])
    if any(len(row) != row_len for row in matrix):
        raise ValueError("All rows must have the same length")
    return [[matrix[r][c] for r in range(len(matrix))] for c in range(row_len)]
