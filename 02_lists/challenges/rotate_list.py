"""
Challenge: Rotate List
Module: Introduction to Lists

Implement the function(s) below. Run tests with:
    pytest tests/02_lists/ -v
"""

from typing import List


def rotate_list(lst: List[int], k: int) -> List[int]:
    """
    Rotate a list to the right by k positions.

    Each step moves every element one place to the right; the last element
    wraps around to the front.

    Args:
        lst: A list of integers.
        k: Number of positions to rotate right (may be larger than the list).

    Returns:
        A new list rotated to the right by k positions.

    Examples:
        >>> rotate_list([1, 2, 3, 4, 5], 2)
        [4, 5, 1, 2, 3]

        >>> rotate_list([1, 2], 3)
        [2, 1]  # k=3 is equivalent to k=1 when len(lst)==2

    Notes:
        - If k is greater than or equal to len(lst), use k % len(lst).
        - A rotation by 0 (or by a multiple of the list length) returns the
          same order.
        - For an empty list, return [] regardless of k.
    """
    pass