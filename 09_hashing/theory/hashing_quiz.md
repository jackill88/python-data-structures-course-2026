# Hashing Quiz

Test your understanding before tackling the coding challenges. Answers are at the bottom.

---

**1.** What is the average time complexity of lookup in a hash table?

- A) O(log n)
- B) O(1)
- C) O(n)
- D) O(n log n)

---

**2.** What happens when two different keys hash to the same bucket?

- A) The hash table crashes
- B) A collision occurs and must be resolved
- C) The second key is rejected
- D) The table automatically sorts keys

---

**3.** Which Python type is NOT hashable and therefore cannot be a dict key?

- A) `tuple` of integers
- B) `frozenset`
- C) `list`
- D) `str`

---

**4.** In chaining collision resolution, each bucket contains:

- A) Exactly one key
- B) A linked list (or list) of entries
- C) A binary search tree only
- D) Nothing — slots are deleted

---

**5.** Load factor is defined as:

- A) Number of hash functions / capacity
- B) Number of entries / capacity
- C) Capacity / number of entries
- D) Number of collisions / n²

---

**6.** For the Two Sum problem on an unsorted array, the optimal approach uses:

- A) Binary search on the array
- B) A hash map storing seen values → indices
- C) A min-heap only
- D) Bubble sort

---

**7.** When should you prefer a BST over a hash table?

- A) When you need O(1) exact lookup only
- B) When you need sorted traversal or range queries
- C) When keys are not comparable
- D) When memory must be minimized always

---

**8.** Which structure only stores unique keys with no associated values?

- A) `dict`
- B) `list`
- C) `set`
- D) `deque`

---

**9.** If `a == b` for two objects, what must be true about their hashes?

- A) `hash(a) == hash(b)`
- B) `hash(a) != hash(b)`
- C) `hash(a) == 0`
- D) Nothing — hashes are unrelated to equality

---

**10.** Rehashing (resizing) a hash table is triggered primarily to:

- A) Sort keys alphabetically
- B) Keep load factor low and chains short
- C) Convert chaining to open addressing
- D) Delete tombstone entries only

---

## Answers

1. **B** — O(1) average with good distribution and resizing.
2. **B** — Collisions are resolved via chaining or probing.
3. **C** — Lists are mutable and unhashable.
4. **B** — Multiple entries can share a bucket.
5. **B** — Load factor = entries / capacity.
6. **B** — Hash map gives O(n) time, O(n) space.
7. **B** — Trees maintain order; hash tables do not.
8. **C** — `set` is a hash-based uniqueness container.
9. **A** — Equal objects must have equal hashes (Python invariant).
10. **B** — Resize when load factor exceeds threshold (~0.75).
