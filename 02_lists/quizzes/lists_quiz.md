# Lists Quiz

10 multiple-choice questions. Answers are at the bottom.

---

**1.** Python `list` random access `arr[i]` is:

- A) O(n)  
- B) O(log n)  
- C) O(1)  
- D) O(n²)  

**2.** `arr.append(x)` on a Python list is:

- A) O(1) amortized  
- B) Always O(n)  
- C) O(log n)  
- D) O(n²)  

**3.** `arr.insert(0, x)` has time complexity:

- A) O(1)  
- B) O(log n)  
- C) O(n)  
- D) O(n log n)  

**4.** A static array's main advantage over a linked list is:

- A) O(1) insert at head  
- B) O(1) random access by index  
- C) No memory overhead  
- D) O(1) delete anywhere  

**5.** Which creates a new list without modifying the original?

- A) `arr.sort()`  
- B) `arr.reverse()`  
- C) `sorted(arr)`  
- D) `arr.append(1)`  

**6.** `arr[-1]` on a non-empty list:

- A) Raises IndexError always  
- B) Returns the last element  
- C) Returns the first element  
- D) Returns a copy of the list  

**7.** Slicing `arr[1:4]` on a list of length 10 creates:

- A) A view sharing memory (always)  
- B) A new list with up to 3 elements  
- C) A tuple  
- D) An error  

**8.** Searching for a value in an unsorted list with `x in arr` is:

- A) O(1)  
- B) O(log n)  
- C) O(n)  
- D) O(n log n)  

**9.** A dynamic array typically achieves O(1) amortized append by:

- A) Using linked nodes  
- B) Over-allocating and resizing (often doubling) when full  
- C) Sorting on each append  
- D) Storing elements in a hash map  

**10.** For interview problems, the default sequential container in Python is:

- A) `tuple`  
- B) `set`  
- C) `list`  
- D) `dict`  

---

## Answers

1. **C** — Indexing uses contiguous storage → O(1).  
2. **A** — Tail append is amortized O(1) for dynamic arrays.  
3. **C** — Inserting at index 0 shifts all elements.  
4. **B** — Arrays support O(1) index-based access.  
5. **C** — `sorted()` returns a new list; `sort()` is in-place.  
6. **B** — Negative indexing counts from the end.  
7. **B** — Slice `[1:4]` yields indices 1, 2, 3 — a new list.  
8. **C** — Linear scan until found or end.  
9. **B** — Geometric resizing spreads copy cost across many appends.  
10. **C** — `list` is mutable, ordered, and supports O(1) access.
