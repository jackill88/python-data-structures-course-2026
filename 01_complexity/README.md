# Module 01: Complexity

Learn how to compare algorithms and express their efficiency using asymptotic notation — the language of technical interviews.

## Learning Objectives

By the end of this module you will be able to:

- Compare two algorithms by growth rate, not just wall-clock time
- Count operations in single and nested loops to derive time complexity
- Express worst-case bounds using Big O notation
- Recognize Θ, Ω, and o notation and when each matters
- Apply summation and product formulas to analyze nested loops
- Classify common interview patterns (search, sort, divide-and-conquer) by complexity

## Lessons

| # | Topic | Theory |
|---|-------|--------|
| 1 | Comparing Algorithms | [theory/01_comparing_algorithms.md](theory/01_comparing_algorithms.md) |
| 2 | Time Complexity of a For Loop | [theory/02_time_complexity_single_loop.md](theory/02_time_complexity_single_loop.md) |
| 3 | Time Complexity of Nested For Loops | [theory/03_time_complexity_nested_loop.md](theory/03_time_complexity_nested_loop.md) |
| 4 | Asymptotic Analysis and Big O | [theory/04_asymptotic_analysis_big_o.md](theory/04_asymptotic_analysis_big_o.md) |
| 5 | Other Asymptotic Notations | [theory/05_other_asymptotic_notations.md](theory/05_other_asymptotic_notations.md) |
| 6 | Useful Formulas | [theory/06_useful_formulas.md](theory/06_useful_formulas.md) |
| 7 | Common Complexity Scenarios | [theory/07_common_complexity_scenarios.md](theory/07_common_complexity_scenarios.md) |

## Quiz

Test your understanding: [quizzes/complexity_quiz.md](quizzes/complexity_quiz.md)

## Challenges

| Challenge | File |
|-----------|------|
| Big O Nested Loop Addition | [challenges/big_o_nested_loop_addition.py](challenges/big_o_nested_loop_addition.py) |
| Big O Nested Loop Subtraction | [challenges/big_o_nested_loop_subtraction.py](challenges/big_o_nested_loop_subtraction.py) |
| Big O Nested Loop Multiplication | [challenges/big_o_nested_loop_multiplication.py](challenges/big_o_nested_loop_multiplication.py) |
| Nested Loop Multiplication (Basic) | [challenges/nested_loop_multiplication_basic.py](challenges/nested_loop_multiplication_basic.py) |
| Nested Loop Multiplication (Intermediate) | [challenges/nested_loop_multiplication_intermediate.py](challenges/nested_loop_multiplication_intermediate.py) |
| Nested Loop Multiplication (Advanced) | [challenges/nested_loop_multiplication_advanced.py](challenges/nested_loop_multiplication_advanced.py) |
| Nested Loop Multiplication (Pro) | [challenges/nested_loop_multiplication_pro.py](challenges/nested_loop_multiplication_pro.py) |

Run tests for this module:

```bash
pytest tests/01_complexity/ -v
```
