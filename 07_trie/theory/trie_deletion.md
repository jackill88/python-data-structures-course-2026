# Trie Deletion

Deleting a word removes its end-of-word marker and prunes nodes that are no longer needed. Deletion is trickier than insert because you must not break other words that share prefixes.

## Algorithm

1. Walk to the node representing the word (return `False` if not found).
2. Unmark `is_end_of_word`.
3. On the way back up (recursion or stack), delete childless nodes that are not end-of-word markers.

## Recursive Implementation

```python
from shared.trie import TrieNode


class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()

    def delete(self, word: str) -> bool:
        """Remove word from trie. Return False if word was not present."""

        def _delete(node: TrieNode, depth: int) -> bool:
            if depth == len(word):
                if not node.is_end_of_word:
                    return False
                node.is_end_of_word = False
                return len(node.children) == 0

            ch = word[depth]
            if ch not in node.children:
                return False

            should_prune = _delete(node.children[ch], depth + 1)

            if should_prune:
                del node.children[ch]
                return len(node.children) == 0 and not node.is_end_of_word

            return False

        return _delete(self.root, 0)
```

## Step-by-Step Trace

Trie contains `"car"`, `"card"`, `"cat"`.

**Delete `"card"`:**

```
Before:  c → a → r* → d*
                 └→ t*

After:   c → a → r*     (d node removed)
                 └→ t*
```

- `d` node: unmark end, no children → prune
- `r` node: still end-of-word (`"car"`) → keep

**Delete `"car"`:**

```
After:   c → a → t*
         (r node removed — no longer end, only child was t-branch)
```

## Delete with Word Count

When duplicates were inserted:

```python
def delete_with_count(self, word: str) -> bool:
    node = self.root
    for ch in word:
        if ch not in node.children:
            return False
        node = node.children[ch]

    if not node.is_end_of_word or node.word_count == 0:
        return False

    node.word_count -= 1
    if node.word_count > 0:
        return True  # still a word here — no pruning

    node.is_end_of_word = False
    # ... prune with recursive helper
    return True
```

## When NOT to Delete a Node

Keep a node if **either**:

- `is_end_of_word` is `True` (another word ends here), **or**
- It has children (serves as prefix for longer words)

```python
def can_prune(node: TrieNode) -> bool:
    return not node.is_end_of_word and len(node.children) == 0
```

## Complexity

| Operation | Time |
|-----------|------|
| Delete word of length L | O(L) |

Space for recursion: O(L) call stack.

## Common Mistakes

1. **Deleting nodes that are still prefixes** — removing `"car"` must not delete the `c → a` path if `"cat"` remains.
2. **Only clearing the flag** — leaving orphan single-child chains wastes space (always prune upward).
3. **Deleting a word that was never inserted** — return `False` and leave trie unchanged.

## Interview Tips

- Clarify whether **duplicate words** are allowed before choosing delete logic.
- If the problem only requires insert + search, you may skip deletion entirely — mention that to the interviewer.
- Deletion is less common than insert/search; focus on getting those perfect first.

## Key Takeaway

Deletion unmarks the terminal node, then **prunes dead branches** on the way up. Shared prefixes for surviving words must remain intact.
