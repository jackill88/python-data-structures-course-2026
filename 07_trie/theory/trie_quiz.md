# Trie Quiz

Test your understanding before tackling the coding challenges. Answers are at the bottom.

---

**1.** What does each root-to-node path in a trie represent?

- A) A hash code
- B) A prefix of at least one stored string
- C) A sorted index
- D) A balanced BST key

---

**2.** What is the time complexity of inserting a word of length L into a trie?

- A) O(1)
- B) O(log L)
- C) O(L)
- D) O(n · L) where n is number of words

---

**3.** After inserting `"car"` and `"card"`, what does `search("ca")` return?

- A) True — `"ca"` is a prefix
- B) False — `is_end_of_word` is False at node `a`... wait, at node after `ca`?
- C) True only if you use `starts_with`, False for exact `search`
- D) Raises an error

---

**4.** Why is a `dict` commonly used for trie children in Python interviews?

- A) It enforces alphabetical order automatically
- B) It handles sparse alphabets and variable character sets flexibly
- C) It guarantees O(1) hash for all Unicode code points without collision
- D) It is required by `heapq`

---

**5.** What must be True at the final node after a successful exact search for `"dog"`?

- A) The node has no children
- B) `is_end_of_word` is True
- C) The node is the root
- D) All siblings are deleted

---

**6.** What is the main space advantage of a trie over storing all strings in a hash set?

- A) Tries always use less memory in every case
- B) Shared prefixes are stored once, reducing redundancy
- C) Tries do not store characters
- D) Tries compress all words into one node

---

**7.** When deleting `"car"` from a trie that also contains `"card"`, which nodes are removed?

- A) The entire trie
- B) Only the end-of-word flag on `r`; the `r` node and `d` subtree remain
- C) The `c` and `a` nodes
- D) The `d` node only

---

**8.** Which problem is a classic trie + DFS application?

- A) Merge two sorted lists
- B) Valid parentheses
- C) Word Search on a 2D board with a dictionary
- D) Reverse a linked list

---

**9.** DFS over trie children in sorted order produces:

- A) Random word order
- B) Lexicographic (dictionary) order
- C) Order of insertion only
- D) Decreasing length order

---

**10.** For exact lookup of a word of length L among n dictionary words, trie time complexity is:

- A) O(log n)
- B) O(n)
- C) O(L) — independent of n
- D) O(n · L) always

---

## Answers

1. **B** — Paths encode prefixes; complete words are paths to nodes with `is_end_of_word`.
2. **C** — One step per character.
3. **C** — Prefix exists but exact search requires `is_end_of_word`; use `starts_with` for prefix checks.
4. **B** — Dicts handle arbitrary alphabets without fixed-size arrays.
5. **B** — Exact search must end at a marked word node.
6. **B** — Common prefixes like `"ca"` in `"cat"` and `"car"` share nodes.
7. **B** — Unmark `r` as end-of-word; keep the path for `"card"`.
8. **C** — Build trie from dictionary; prune invalid prefixes during grid DFS.
9. **B** — Sorting child keys before DFS yields lexicographic output.
10. **C** — Walk is proportional to word length, not dictionary size.
