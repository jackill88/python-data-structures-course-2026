# Structure of a Trie

Every trie is a rooted tree. The **root** represents the empty string. Each edge is labeled with a character, and each node stores whether a word ends there.

## Node Anatomy

```python
from shared.trie import TrieNode


class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()

    # TrieNode fields:
    #   children: dict[str, TrieNode]  — next characters
    #   is_end_of_word: bool           — True if a word ends at this node
```

### Why a dictionary for children?

| Approach | When to use |
|----------|-------------|
| `dict[str, TrieNode]` | General alphabet, sparse children — **default in interviews** |
| Fixed array of size 26 | Lowercase a–z only — slightly faster, more memory |
| `defaultdict` / `TrieNode` factory | Cleaner insert code in Python |

```python
# Fixed-array variant for lowercase English
class ArrayTrieNode:
    def __init__(self) -> None:
        self.children: list["ArrayTrieNode | None"] = [None] * 26
        self.is_end_of_word: bool = False

    def _index(self, ch: str) -> int:
        return ord(ch) - ord("a")
```

## Visual Example

Insert `"cat"`, `"car"`, `"dog"`:

```
         (root)
        /      \
       c        d
       |        |
       a        o
      / \       |
     t   r      g*
    *    *
```

`*` = `is_end_of_word = True`

- `"cat"` and `"car"` share the path `c → a`
- `"dog"` is a separate branch

## Path = Prefix

The string spelled along any root-to-node path is a **prefix** stored in the trie:

```python
def has_prefix(trie: Trie, prefix: str) -> bool:
    node = trie.root
    for ch in prefix:
        if ch not in node.children:
            return False
        node = node.children[ch]
    return True  # prefix exists (may or may not be a complete word)


# After inserting cat, car, dog:
# has_prefix(trie, "ca")  → True
# has_prefix(trie, "cab") → False
```

## Storing Extra Data at Nodes

Interview problems often augment nodes:

```python
class TrieNode:
    def __init__(self) -> None:
        self.children: dict[str, "TrieNode"] = {}
        self.is_end_of_word: bool = False
        self.word_count: int = 0      # how many times word ends here
        self.prefix_count: int = 0    # how many words pass through
```

| Field | Use case |
|-------|----------|
| `word_count` | Count duplicate insertions |
| `prefix_count` | Count words with a given prefix |
| `word` | Store full word at end node (avoids rebuilding during DFS) |

## Complexity of Structure

For `n` words with average length `L` and alphabet size `σ`:

| Metric | Bound |
|--------|-------|
| Insert one word | O(L) |
| Space (worst case) | O(n · L · σ) with arrays; O(total chars) with dicts |
| Height | At most longest word length |

## Common Pitfalls

1. **Forgetting `is_end_of_word`** — inserting `"car"` then `"card"` requires marking both `r` and `d` nodes appropriately.
2. **Creating nodes too early on delete** — only remove nodes that become unused (covered in deletion lesson).
3. **Off-by-one on empty string** — usually the empty string is not stored; root is never marked as end-of-word.

## Key Takeaway

A trie node holds **child pointers** and an **end-of-word flag**. Paths from the root encode prefixes; the dict-based child map is the most flexible choice for interview problems.
