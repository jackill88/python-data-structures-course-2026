"""
Challenge: Trie Find All Words
Module: Trie

Implement the function(s) below. Run tests with:
    pytest tests/07_trie/ -v
"""

from typing import List
from shared.trie import TrieNode


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        pass

    def find_all_words(self) -> List[str]:
        """Return all words stored in the trie."""
        pass
