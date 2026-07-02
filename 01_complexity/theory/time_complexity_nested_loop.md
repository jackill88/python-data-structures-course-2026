# Measuring Time Complexity of Nested For Loops

Nested loops multiply iteration counts. Two loops each running `n` times with O(1) inner bodies give **O(n²)**.

## Classic nested pattern

```python
def print_pairs(n: int) -> None:
  for i in range(n):           # outer: n
    for j in range(n):         # inner: n per outer
      print(i, j)              # O(1)
# Total iterations: n × n = n² → O(n²)
```

## Dependent inner bound

When the inner limit depends on the outer index, sum the iterations.

```python
def triangular_work(n: int) -> int:
  count = 0
  for i in range(n):
    for j in range(i):         # j runs 0..i-1
      count += 1
  return count
# Iterations: 0 + 1 + 2 + ... + (n-1) = n(n-1)/2 → O(n²)
```

## Mixed bounds

```python
def mixed_nested(n: int, m: int) -> None:
  for i in range(n):
    for j in range(m):
      pass
# Time: O(n × m)
# If m ≈ n, this is O(n²); if m is constant, O(n)
```

## Three nested loops

```python
def cube(n: int) -> int:
  total = 0
  for i in range(n):
    for j in range(n):
      for k in range(n):
        total += 1
  return total
# Time: O(n³)
```

## Inner loop not starting at zero

```python
def analyze(n: int) -> int:
  ops = 0
  for i in range(n):
    for j in range(i, i + n):   # always n iterations
      ops += 1
  return ops
# Outer: n, inner: n each → O(n²)
```

## Analyzing technique

1. Determine outer loop iterations (often `n`).
2. Express inner iterations as a function of outer variable.
3. Sum or multiply to get total operations.
4. Keep the dominant term.

```python
# Example: j runs from i to n-1
# Sum_{i=0}^{n-1} (n - i) = n + (n-1) + ... + 1 = n(n+1)/2 → O(n²)
```

## Key takeaway

Nested loops usually mean **multiply** loop counts. When the inner bound varies, **sum** over the outer variable and simplify to Big O.
