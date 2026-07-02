# Complexity Quiz

10 multiple-choice questions. Answers are at the bottom.

---

**1.** What does O(n) primarily describe?

- A) Exact runtime in seconds  
- B) Worst-case upper bound on growth rate  
- C) Best-case lower bound  
- D) Average memory usage only  

**2.** A single `for i in range(n)` loop with O(1) body has time complexity:

- A) O(1)  
- B) O(log n)  
- C) O(n)  
- D) O(n²)  

**3.** Two nested loops, each `range(n)`, with O(1) inner work:

- A) O(n)  
- B) O(n log n)  
- C) O(n²)  
- D) O(2ⁿ)  

**4.** The sum 1 + 2 + … + (n−1) is:

- A) O(n)  
- B) O(n log n)  
- C) O(n²)  
- D) O(n³)  

**5.** Binary search on a sorted array of size n is:

- A) O(1)  
- B) O(log n)  
- C) O(n)  
- D) O(n²)  

**6.** Which notation gives a tight bound (both upper and lower)?

- A) O  
- B) Ω  
- C) Θ  
- D) o  

**7.** An algorithm that must read every element of an array of size n has time complexity at least:

- A) O(1)  
- B) Ω(n)  
- C) O(log n)  
- D) O(n²)  

**8.** Merge sort on n elements is typically:

- A) O(n)  
- B) O(n log n)  
- C) O(n²)  
- D) O(2ⁿ)  

**9.** Halving n in a while loop until n ≤ 1 runs approximately:

- A) n times  
- B) log n times  
- C) n² times  
- D) 2ⁿ times  

**10.** Constants and lower-order terms in Big O are:

- A) Always kept  
- B) Kept only for space  
- C) Dropped  
- D) Multiplied together  

---

## Answers

1. **B** — Big O is an upper bound on asymptotic growth.  
2. **C** — n iterations × O(1) work = O(n).  
3. **C** — n × n = n² iterations.  
4. **C** — n(n−1)/2 = O(n²).  
5. **B** — Each step halves the search space.  
6. **C** — Θ means tight bound: O and Ω both hold.  
7. **B** — Must touch all n elements → Ω(n).  
8. **B** — Merge sort is Θ(n log n).  
9. **B** — Repeated halving → logarithmic iterations.  
10. **C** — Only the dominant term matters; constants are ignored.
