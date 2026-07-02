from __future__ import annotations

from typing import Dict, Optional


class TrieNode:
    """Trie node with children map and end-of-word flag."""

    def __init__(self):
        self.children: Dict[str, TrieNode] = {}
        self.is_end_of_word: bool = False
