# What Is a Trie?

A **trie** (pronounced "try," from *re*trieval) is a tree-shaped data structure that stores strings character by character. Each path from the root to a marked node represents a **prefix** (or complete word).

Unlike a hash table that treats each key as an opaque blob, a trie exposes the **internal structure of strings** — making prefix queries natural.

## Why Tries Matter in Interviews

| Problem type | Why a trie helps |
|--------------|------------------|
| Autocomplete / prefix search | Traverse only the subtree for `"ca"` to find `"cat"`, `"car"`, `"can"` |
| Word search on a board | Build a trie from the dictionary; prune DFS early when prefix is invalid |
| Longest common prefix | Walk down while all words share the same next character |
| Lexicographic sort of strings | DFS through children in alphabetical order |
| Spell checker / word validation | O(L) lookup where L = word length |

## Trie vs Hash Set vs Sorted Array

```python
words = ["cat", "car", "card", "dog", "dove"]

# Hash set — O(L) per lookup, no prefix queries
word_set = set(words)
print("cat" in word_set)        # True
print(any(w.startswith("ca") for w in word_set))  # O(n * L) scan

# Sorted array + binary search — good for exact match, awkward for prefixes
sorted_words = sorted(words)

# Trie — O(L) exact match AND prefix queries
# (full implementation in later lessons)
```

| Structure | Exact search | Prefix search | Sorted output | Space |
|-----------|-------------|---------------|---------------|-------|
| Hash set | O(L) avg | O(n · L) scan | No | O(n · L) |
| Sorted array | O(L log n) | O(L log n) with extra work | Yes | O(n · L) |
| Trie | O(L) | O(L + k) for k matches | Yes (DFS) | O(n · L) worst case |

## Real-World Analogy

Think of a filing cabinet where each drawer is labeled with one character. To store `"cat"`:

```
root → c → a → t (end of word)
```

To store `"car"`:

```
root → c → a → r (end of word)
         └── t (end of word)   ← shared prefix "ca"
```

## When to Reach for a Trie

**Use a trie when:**

- You need **prefix** or **starts-with** queries
- You process many strings that **share prefixes**
- You want **sorted** string output without sorting every time
- Input is a **dictionary** of words searched repeatedly (Word Search II)

**Skip a trie when:**

- You only need exact key lookup → `dict` / `set` is simpler
- Alphabet is huge and strings are random with no shared prefixes → trie space may not pay off
- You need numeric ordering → use a BST or heap instead

## Python Building Blocks

This course uses `TrieNode` from `shared.trie`:

```python
from shared.trie import TrieNode

root = TrieNode()
# Each node has:
#   children: dict mapping char → TrieNode
#   is_end_of_word: bool
```

## Interview Tips

1. **Clarify the alphabet** — lowercase English letters (26 children) vs Unicode (use a `dict` of children).
2. **Distinguish prefix vs word** — a node can be an end-of-word *and* have children (e.g., `"car"` and `"card"`).
3. **Space trade-off** — a trie can use more memory than a hash set but wins on prefix operations.
4. **Backtracking + trie** — classic combo for grid word-search problems.

## Key Takeaway

A trie organizes strings by **shared prefixes**, giving O(L) lookups and efficient prefix-based operations — essential whenever the problem mentions autocomplete, dictionary words, or lexicographic ordering.
