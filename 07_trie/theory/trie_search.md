# Trie Search

Trie search comes in three flavors: **exact word lookup**, **prefix existence**, and **collecting all words with a prefix**. All are O(L) in the length of the query.

## Exact Search

```python
from shared.trie import TrieNode


class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()

  # assume insert() is implemented

    def search(self, word: str) -> bool:
        """Return True if word was inserted (not just a prefix)."""
        node = self.root
        for ch in word:
            if ch not in node.children:
                return False
            node = node.children[ch]
        return node.is_end_of_word
```

### Trace

After inserting `"car"` and `"card"`:

```python
trie.search("car")   # True  — node 'r' is end-of-word
trie.search("card")  # True
trie.search("ca")    # False — prefix exists but is_end_of_word is False
trie.search("cab")   # False — path breaks at 'b'
```

## Prefix Search (Starts With)

```python
def starts_with(self, prefix: str) -> bool:
    node = self.root
    for ch in prefix:
        if ch not in node.children:
            return False
        node = node.children[ch]
    return True
```

Use `starts_with` for autocomplete validation — if it returns `False`, no dictionary word begins with that prefix.

## Collect All Words Under a Prefix

DFS from the node reached by the prefix:

```python
def _collect(self, node: TrieNode, path: str, result: list[str]) -> None:
    if node.is_end_of_word:
        result.append(path)
    for ch in sorted(node.children):  # sorted for lexicographic order
        self._collect(node.children[ch], path + ch, result)


def find_words_with_prefix(self, prefix: str) -> list[str]:
    node = self.root
    for ch in prefix:
        if ch not in node.children:
            return []
        node = node.children[ch]

    result: list[str] = []
    self._collect(node, prefix, result)
    return result


# After inserting cat, car, card:
# find_words_with_prefix("ca") → ["car", "card", "cat"]  (sorted)
```

## Search with Wildcard

Match `.` against any child — classic backtracking:

```python
def _search_pattern(self, node: TrieNode, word: str, i: int) -> bool:
    if i == len(word):
        return node.is_end_of_word

    ch = word[i]
    if ch == ".":
        return any(
            self._search_pattern(child, word, i + 1)
            for child in node.children.values()
        )

    if ch not in node.children:
        return False
    return self._search_pattern(node.children[ch], word, i + 1)


def search_pattern(self, word: str) -> bool:
    return self._search_pattern(self.root, word, 0)


# search_pattern("c.r") matches "car"
```

## Word Search on a Grid (Pattern)

Build trie from dictionary, DFS from each cell:

```python
def find_words_on_board(board: list[list[str]], dictionary: list[str]) -> list[str]:
  trie = Trie()
  for w in dictionary:
      trie.insert(w)

  rows, cols = len(board), len(board[0])
  found: set[str] = set()

  def dfs(r: int, c: int, node: TrieNode, path: str) -> None:
      if node.is_end_of_word:
          found.add(path)
      if r < 0 or c < 0 or r >= rows or c >= cols:
          return
      ch = board[r][c]
      if ch not in node.children:
          return
      board[r][c] = "#"  # mark visited
      for dr, dc in ((0, 1), (0, -1), (1, 0), (-1, 0)):
          dfs(r + dr, c + dc, node.children[ch], path + ch)
      board[r][c] = ch  # restore

  for r in range(rows):
      for c in range(cols):
          dfs(r, c, trie.root, "")

  return sorted(found)
```

## Complexity

| Operation | Time | Notes |
|-----------|------|-------|
| `search(word)` | O(L) | L = word length |
| `starts_with(prefix)` | O(P) | P = prefix length |
| Collect k words under prefix | O(P + k · L) | DFS visits each matching word |

## Interview Tips

1. **Exact vs prefix** — always check `is_end_of_word` for exact match.
2. **Early termination** — in grid DFS, stop descending when trie has no matching child.
3. **Store word at node** — storing the full word at end nodes avoids `path + ch` string concatenation cost in hot loops.

## Key Takeaway

Search walks the same path as insert. Exact lookup requires `is_end_of_word`; prefix lookup stops as soon as the path exists; collection adds DFS over the subtree.
