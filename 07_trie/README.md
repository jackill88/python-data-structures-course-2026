# Module 07 — Trie

Master prefix trees for fast string lookup, autocomplete, dictionary problems, and lexicographic ordering — a staple of medium-to-hard interview questions.

## Learning Objectives

By the end of this module you should be able to:

- Explain what a trie is and when it beats a hash set or sorted list
- Describe trie node structure and how paths encode prefixes
- Implement insert, search, and delete on a trie
- Analyze time and space complexity in terms of word length
- Apply tries to word search, prefix matching, and sorted string output
- Recognize trie variants: compressed tries, suffix tries, and word-count tracking

## Theory Lessons

| # | Topic | File |
|---|-------|------|
| 1 | What Is a Trie | [theory/01_what_is_a_trie.md](theory/01_what_is_a_trie.md) |
| 2 | Structure of a Trie | [theory/02_structure_of_a_trie.md](theory/02_structure_of_a_trie.md) |
| 3 | Trie Insertion | [theory/03_trie_insertion.md](theory/03_trie_insertion.md) |
| 4 | Trie Search | [theory/04_trie_search.md](theory/04_trie_search.md) |
| 5 | Trie Deletion | [theory/05_trie_deletion.md](theory/05_trie_deletion.md) |
| 6 | Quiz | [theory/06_trie_quiz.md](theory/06_trie_quiz.md) |

## Coding Challenges

Run all module tests:

```bash
pytest tests/07_trie/ -v
```

| Challenge | File |
|-----------|------|
| Trie Word Count | [challenges/trie_word_count.py](challenges/trie_word_count.py) |
| Trie Find All Words | [challenges/trie_find_all_words.py](challenges/trie_find_all_words.py) |
| List Sort Using Trie | [challenges/list_sort_using_trie.py](challenges/list_sort_using_trie.py) |
| Word Formation Trie | [challenges/word_formation_trie.py](challenges/word_formation_trie.py) |

## Suggested Study Path

1. Read theory lessons 1–5 in order.
2. Take the quiz and review any missed concepts.
3. Implement **Trie Word Count**, then **Trie Find All Words**, before tackling **List Sort Using Trie** and **Word Formation Trie**.
