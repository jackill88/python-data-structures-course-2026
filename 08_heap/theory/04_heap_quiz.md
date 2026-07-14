# Heap Quiz

Test your understanding before tackling the coding challenges. Answers are at the bottom.

---

**1.** In a max-heap stored as an array, where is the largest element?

- A) Index `n - 1`
- B) Index `0` (root)
- C) Leftmost leaf
- D) Random position

---

**2.** What are the indices of the children of node at index `i` in a 0-based heap array?

- A) `i - 1` and `i + 1`
- B) `2i` and `2i + 1`
- C) `2i + 1` and `2i + 2`
- D) `i // 2` and `i // 2 + 1`

---

**3.** What is the time complexity of `heapq.heappush` and `heapq.heappop`?

- A) O(1)
- B) O(log n)
- C) O(n)
- D) O(n log n)

---

**4.** What is the time complexity of `heapq.heapify(arr)` on n elements?

- A) O(1)
- B) O(log n)
- C) O(n)
- D) O(n log n)

---

**5.** How do you simulate a max-heap using Python's `heapq`?

- A) Use `sorted()` instead
- B) Negate values on push/pop
- C) Call `heapq.maxify()`
- D) Use a `set`

---

**6.** To find the k **largest** elements in an unsorted array in O(n log k) time, you should use:

- A) A max-heap of size k
- B) A min-heap of size k
- C) Full sort
- D) A stack of size k

---

**7.** After `heappop`, why is the last element moved to the root?

- A) To sort the array
- B) To keep the tree complete before sift-down restores the heap property
- C) Because the root is always duplicated
- D) To convert to max-heap

---

**8.** Which operation is O(1) on a heap?

- A) `peek` (view min/max)
- B) `push`
- C) `pop`
- D) `build-heap`

---

**9.** A heap is always a:

- A) Full binary tree
- B) Complete binary tree
- C) Perfect binary tree
- D) Balanced BST

---

**10.** Merge K sorted linked lists is efficiently solved with:

- A) K separate stacks
- B) A min-heap of size K holding the current head of each list
- C) Hash table of all values
- D) Trie of list nodes

---

## Answers

1. **B** — Root holds the maximum in a max-heap.
2. **C** — Left child `2i+1`, right child `2i+2`.
3. **B** — Sift up/down is logarithmic in tree height.
4. **C** — Bottom-up heapify is linear.
5. **B** — Push `-x`, pop and negate.
6. **B** — Min-heap of size k; root is the k-th largest survivor.
7. **B** — Maintains completeness; sift-down fixes ordering.
8. **A** — Root access is constant time.
9. **B** — Complete tree → compact array with no gaps.
10. **B** — Always extract smallest current head, push next from that list.
