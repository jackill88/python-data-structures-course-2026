# Trees Quiz

Test your understanding before tackling the coding challenges. Answers are at the bottom.

---

**1.** A binary tree with n nodes has how many edges?

- A) n
- B) n − 1
- C) n + 1
- D) 2n

---

**2.** In-order traversal of a valid BST produces:

- A) Reverse sorted values
- B) Random order
- C) Sorted ascending values (no duplicates) or non-decreasing with duplicate policy
- D) Level-by-level order

---

**3.** The worst-case height of a BST built by inserting sorted values 1..n is:

- A) O(log n)
- B) O(√n)
- C) O(n)
- D) O(1)

---

**4.** A complete binary tree is best suited for:

- A) AVL rotations
- B) Array-based heap representation
- C) Skewed linked-list emulation
- D) B-tree disk blocks only

---

**5.** To delete a BST node with two children, you typically:

- A) Remove both subtrees
- B) Replace with in-order successor or predecessor, then delete successor
- C) Always replace with parent
- D) Convert to a graph first

---

**6.** AVL trees maintain balance by ensuring:

- A) All leaves have the same depth always
- B) Balance factor ∈ {−1, 0, 1} at every node
- C) Every node is red or black
- D) Each node has exactly two children

---

**7.** Red-Black tree property that prevents two consecutive red nodes implies:

- A) No odd cycles
- B) Red parent forces black children
- C) Root must be red
- D) All leaves must be at depth log n

---

**8.** Post-order traversal is especially useful when you need to:

- A) Print BST in sorted order
- B) Process children before the node (e.g., subtree height, delete tree)
- C) Visit root before subtrees
- D) Traverse level by level

---

**9.** 2-3 tree insertion when a leaf overflows typically:

- A) Rotates the root left only
- B) Splits the node and promotes the middle key to the parent
- C) Converts to adjacency matrix
- D) Deletes the smallest key

---

**10.** Searching for a value in a balanced BST of n nodes takes:

- A) O(n)
- B) O(log n)
- C) O(n log n)
- D) O(1) always

---

## Answers

1. **B** — Trees have exactly n − 1 edges.
2. **C** — In-order visits left, node, right → ascending in BST.
3. **C** — Sorted insert creates a right-skewed chain of height n − 1.
4. **B** — Complete trees map to arrays for heaps.
5. **B** — Two-child delete uses successor/predecessor replacement.
6. **B** — AVL balance factor is height(left) − height(right) in {−1,0,1}.
7. **B** — No two consecutive reds is a core RB rule.
8. **B** — Post-order = left, right, node (bottom-up).
9. **B** — Split and promote is the 2-3 / 2-3-4 insert fix.
10. **B** — Balanced BST search is O(log n).
