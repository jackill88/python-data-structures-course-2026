"""
Challenge: Rearrange Positive Negative
Module: Introduction to Lists

Implement the function(s) below. Run tests with:
    pytest tests/02_lists/ -v
"""

from typing import List


def rearrange_positive_negative(lst: List[int]) -> List[int]:
    """
    Rearrange a list so every negative integer appears before every
    non-negative integer (zero and positive values).

    The relative order inside each group does not matter.

    Args:
        lst: A list of integers.

    Returns:
        A new list containing the same values, partitioned so all negatives
        come first, followed by zeros and positives.

    Examples:
        >>> rearrange_positive_negative([3, -1, 2, -4, 5])
        [-1, -4, 3, 2, 5]  # any order within each group is valid

        >>> rearrange_positive_negative([0, -2, 1])
        [-2, 0, 1]

    Notes:
        - Treat zero as non-negative (it belongs with positives).
        - You may solve this in O(n) time with two pointers or extra space.
    """
    
    pass
