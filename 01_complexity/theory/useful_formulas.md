# Useful Formulas

Nested-loop analysis often reduces to standard sums. Memorize these to derive Big O quickly in interviews.

## Arithmetic series

Sum of first `n` integers:

\[
1 + 2 + \cdots + n = \frac{n(n+1)}{2} = O(n^2)
\]

```python
def triangular_number(n: int) -> int:
  total = 0
  for i in range(1, n + 1):
    total += i
  return total
# Loop runs n times, but nested variants sum to n(n+1)/2
```

## Triangular sum (inner loop depends on outer)

```python
def nested_dependent(n: int) -> int:
  count = 0
  for i in range(n):
    for j in range(i + 1):
      count += 1
  return count
# Iterations: 1 + 2 + ... + n = n(n+1)/2 → O(n²)
```

## Sum of squares

\[
1^2 + 2^2 + \cdots + n^2 = \frac{n(n+1)(2n+1)}{6} = O(n^3)
\]

```python
def sum_of_squares(n: int) -> int:
  return n * (n + 1) * (2 * n + 1) // 6
```

## Geometric series

\[
1 + 2 + 4 + \cdots + 2^k = 2^{k+1} - 1
\]

When you **halve** the problem each step, you get **O(log n)** iterations.

```python
def halving_steps(n: int) -> int:
  steps = 0
  while n > 1:
    n //= 2
    steps += 1
  return steps
# steps ≈ log₂(n) → O(log n)
```

## Logarithmic identities

| Identity | Use case |
|----------|----------|
| log(ab) = log a + log b | Combine factors |
| log(a/b) = log a − log b | Ratio of sizes |
| a^(log_b n) = n^(log_b a) | Change of base |

## Product of loops

```python
# for i in range(n):
#   for j in range(m):
# → n × m iterations → O(n·m)
```

## Harmonic series (good to recognize)

\[
H_n = 1 + \frac{1}{2} + \frac{1}{3} + \cdots + \frac{1}{n} \approx O(\log n)
\]

Appears in some amortized analyses (e.g., certain cache behaviors).

## Quick reference

| Pattern | Sum / Count | Big O |
|---------|-------------|-------|
| `for i in range(n)` | n | O(n) |
| `for j in range(i)` nested | n(n−1)/2 | O(n²) |
| Triple nested `n` each | n³ | O(n³) |
| Halve `n` each step | log n | O(log n) |
| Double `i` each step | log n | O(log n) |

```python
def double_each_step(n: int) -> int:
  i = 1
  steps = 0
  while i < n:
    i *= 2
    steps += 1
  return steps
# i takes values 1, 2, 4, 8, ... < n → O(log n)
```

## Key takeaway

Most interview loop analysis uses **arithmetic sums** (→ O(n²)) or **halving/doubling** (→ O(log n)). Write the sum, keep the dominant term, drop constants.
