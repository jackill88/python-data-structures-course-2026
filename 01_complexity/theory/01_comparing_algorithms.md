# Comparing Algorithms

Two solutions to the same problem can behave very differently as input size grows. **Comparing algorithms** means judging which approach scales better, not which runs faster on a single small test case.

## Why not just time them?

Wall-clock time depends on hardware, language, compiler optimizations, and current system load. Interviews (and computer science) use **asymptotic analysis**: how runtime or memory grows as input size `n` approaches infinity.

```python
import time

def find_max_linear(nums: list[int]) -> int:
    """Scan every element once — O(n)."""
    maximum = nums[0]
    for x in nums[1:]:
        if x > maximum:
            maximum = x
    return maximum


def find_max_sort(nums: list[int]) -> int:
    """Sort then read last — O(n log n)."""
    return sorted(nums)[-1]


# On n = 1_000 both feel instant, but linear wins as n grows.
data = list(range(1_000_000))

start = time.perf_counter()
find_max_linear(data)
linear_time = time.perf_counter() - start

start = time.perf_counter()
find_max_sort(data)
sort_time = time.perf_counter() - start

print(f"linear: {linear_time:.4f}s, sort: {sort_time:.4f}s")
```

## Correctness vs efficiency

An algorithm must be **correct** first. Among correct solutions, prefer the one with better time and space complexity for the expected input size.

| Criterion | Question to ask |
|-----------|-----------------|
| Time | How many basic operations grow with `n`? |
| Space | How much extra memory is allocated? |
| Trade-offs | Can we use O(n) space to reach O(n) time? |

## Growth rate beats constants

An O(n) algorithm with a large constant factor can beat O(n²) on small inputs. Interview answers focus on **dominant term at scale**:

```python
# Algorithm A: 1000n operations  → O(n)
# Algorithm B: n² operations     → O(n²)
#
# For n = 10:   A does 10,000 ops; B does 100 ops   → B wins
# For n = 10_000: A does 10M ops; B does 100M ops   → A wins
```

## Practical comparison workflow

1. Identify input size variable(s) — usually `n`, sometimes `m`, `k`.
2. Count operations in the worst case (or average, if stated).
3. Drop lower-order terms and constants.
4. Compare Big O classes: O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ).

## Key takeaway

Always compare algorithms by **asymptotic growth**. A clever O(n log n) sort beats a simple O(n²) sort on large datasets, even if the simpler code looks shorter.
