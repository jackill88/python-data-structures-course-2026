# Trie Insertion

Inserting a word walks from the root, creating nodes for any missing characters, then marks the final node as an end of word.

## Algorithm

1. Start at `root`.
2. For each character `ch` in the word:
   - If `ch` not in `node.children`, create a new `TrieNode`.
   - Move to `node.children[ch]`.
3. Set `node.is_end_of_word = True`.

## Implementation

```python
from shared.trie import TrieNode


class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end_of_word = True
```

## Step-by-Step Trace

Insert `"car"`, then `"card"`, then `"cat"`:

```python
trie = Trie()

for word in ["car", "card", "cat"]:
    trie.insert(word)

# After "car":   root → c → a → r* 
# After "card":  root → c → a → r* → d*
# After "cat":   root → c → a → r* → d*
#                              └→ t*
```

## Insert with Word Count

When duplicate words are allowed:

```python
def insert_with_count(self, word: str) -> None:
    node = self.root
    for ch in word:
        if ch not in node.children:
            node.children[ch] = TrieNode()
        node = node.children[ch]
        node.prefix_count = getattr(node, "prefix_count", 0) + 1
    node.is_end_of_word = True
    node.word_count = getattr(node, "word_count", 0) + 1
```

## Bulk Insert

```python
def insert_many(self, words: list[str]) -> None:
    for word in words:
        self.insert(word)


words = ["apple", "app", "apricot", "banana"]
trie = Trie()
trie.insert_many(words)

# "app" is a prefix of "apple" — both are valid words
assert trie.root.children["a"].children["p"].children["p"].is_end_of_word
```

## Complexity

| Operation | Time | Extra space per insert |
|-----------|------|------------------------|
| Insert word of length L | O(L) | O(L) new nodes worst case (no shared prefix) |
| Insert n words | O(n · L) | — |

## Interview Variations

### Insert from a 2D board (Word Search II)

Build the trie once from the dictionary, then DFS on the board following trie edges — prune when the current prefix is not in the trie.

### Insert with wildcard

Not a standard insert — but after building the trie, search may allow `.` to match any child (covered in search lesson).

## Common Mistakes

- **Overwriting `is_end_of_word`** — inserting a prefix of an existing word must not clear the longer word's end marker on shared nodes.
- **Assuming children exist** — always check or create before descending.
- **Inserting empty string** — clarify with interviewer; usually a no-op or mark root (rare).

## Key Takeaway

Insertion is a single downward walk: **create missing nodes, then flag the terminus**. Time is O(L) per word, and shared prefixes are stored only once.
