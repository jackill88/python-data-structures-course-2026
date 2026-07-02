# Linked Lists Quiz

10 multiple-choice questions. Answers are at the bottom.

---

**1.** Accessing the element at index `i` in a singly linked list of length n is:

- A) O(1)  
- B) O(log n)  
- C) O(n)  
- D) O(n²)  

**2.** Inserting at the **head** of a singly linked list is:

- A) O(1)  
- B) O(log n)  
- C) O(n)  
- D) O(n²)  

**3.** In a singly linked list, each node contains:

- A) Value only  
- B) Value and `next` pointer  
- C) Value, `prev`, and `next`  
- D) Index and value  

**4.** Deleting the head of a non-empty singly linked list is:

- A) O(1)  
- B) O(n)  
- C) O(n log n)  
- D) Impossible  

**5.** A doubly linked list node has:

- A) Only `next`  
- B) Only `prev`  
- C) Both `prev` and `next`  
- D) Parent and child pointers  

**6.** Deleting a node in a doubly linked list when you have a reference to that node is:

- A) O(1)  
- B) O(n)  
- C) O(log n)  
- D) O(n²)  

**7.** Compared to a Python list, a linked list typically uses:

- A) Less memory per element always  
- B) More memory per element due to pointer overhead  
- C) No extra memory  
- D) Contiguous storage  

**8.** The dummy (sentinel) head technique helps with:

- A) Sorting in O(1)  
- B) Simplifying deletion when the head may change  
- C) O(1) random access  
- D) Doubling list capacity  

**9.** Insert at tail with only a head pointer (no tail) is:

- A) O(1)  
- B) O(n)  
- C) O(log n)  
- D) O(1) amortized  

**10.** Floyd's cycle detection (slow/fast pointers) applies to:

- A) Sorted arrays only  
- B) Singly linked lists  
- C) Hash maps only  
- D) Binary trees only  

---

## Answers

1. **C** — Must traverse from head up to i nodes.  
2. **A** — Create node, point to old head, update head.  
3. **B** — Singly linked nodes store value and `next`.  
4. **A** — Return `head.next`; no traversal needed.  
5. **C** — Doubly linked nodes link both directions.  
6. **A** — Rewire `prev` and `next` of neighbors.  
7. **B** — Each node stores value plus pointer(s).  
8. **B** — Dummy node provides a stable predecessor before the real head.  
9. **B** — Must walk to the last node.  
10. **B** — Classic tortoise-and-hare on linked list cycles.
