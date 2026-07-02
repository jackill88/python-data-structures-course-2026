from __future__ import annotations

from collections import deque
from typing import Deque, Iterable, List, Optional


class TreeNode:
    """Binary tree node."""

    def __init__(
        self,
        val: int = 0,
        left: Optional[TreeNode] = None,
        right: Optional[TreeNode] = None,
    ):
        self.val = val
        self.left = left
        self.right = right

    @classmethod
    def from_level_order(cls, values: Iterable[Optional[int]]) -> Optional[TreeNode]:
        """Build a binary tree from level-order values (None = missing child)."""
        iterator = iter(values)
        try:
            first = next(iterator)
        except StopIteration:
            return None
        if first is None:
            return None

        root = cls(first)
        queue: Deque[TreeNode] = deque([root])
        for left_val, right_val in _pairwise(iterator):
            node = queue.popleft()
            if left_val is not None:
                node.left = cls(left_val)
                queue.append(node.left)
            if right_val is not None:
                node.right = cls(right_val)
                queue.append(node.right)
        return root


def _pairwise(iterator):
    left = None
    for value in iterator:
        if left is None:
            left = value
        else:
            yield left, value
            left = None
    if left is not None:
        yield left, None
