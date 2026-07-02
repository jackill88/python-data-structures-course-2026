"""
Challenge: Trie Word Count
Module: Trie

Implement the function(s) below. Run tests with:
    pytest tests/07_trie/ -v
"""

from shared.trie import TrieNode


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        pass

    def count_words(self) -> int:
        """Return total number of words stored in the trie."""
        pass
