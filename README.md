# Data Structures for Coding Interviews in Python

A self-paced, test-driven course for mastering data structures and algorithmic complexity — built for interview preparation.

## Learning Objectives

After finishing this course, you will be able to:

- Assess algorithm performance across best-, average-, and worst-case time and space complexity
- Derive Big O notation for single and nested loops by tallying elementary operations
- Use summation formulas and logarithmic identities to reduce asymptotic expressions
- Tackle array and list interview questions while weighing time versus space trade-offs
- Create and work with singly and doubly linked lists in Python
- Construct stacks and queues and apply them to well-known interview problems
- Build graphs, trees, tries, heaps, and hash tables and address problems built around them

## Course Structure

| Module | Topic | Challenges |
|--------|-------|------------|
| [01_complexity](01_complexity/README.md) | Complexity Measures | 7 |
| [02_lists](02_lists/README.md) | Lists & Arrays | 11 |
| [03_linked_lists](03_linked_lists/README.md) | Linked Lists | 11 |
| [04_stacks_queues](04_stacks_queues/README.md) | Stacks & Queues | 10 |
| [05_graphs](05_graphs/README.md) | Graphs | 9 |
| [06_trees](06_trees/README.md) | Trees | 5 |
| [07_trie](07_trie/README.md) | Tries | 4 |
| [08_heap](08_heap/README.md) | Heaps | 3 |
| [09_hashing](09_hashing/README.md) | Hashing | 12 |
| [10_summary](10_summary/README.md) | Summary | — |

Each module contains:

- **`theory/`** — Markdown lessons with explanations and Python code examples
- **`quizzes/`** or **`theory/*_quiz.md`** — Self-check multiple-choice quizzes
- **`challenges/`** — Python files with empty function stubs for you to implement

Tests live in **`tests/`**, organized by module. One test file per challenge.

## Getting Started

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Study a module

Open the module `README.md`, read the theory lessons in order, then attempt the challenges.

### 3. Implement challenges

Each challenge file in `{module}/challenges/` contains function stubs marked with `pass`. Replace them with your solution.

Example workflow for Module 1:

```bash
# Read theory
# Edit: 01_complexity/challenges/big_o_nested_loop_addition.py

# Run tests for one challenge
pytest tests/01_complexity/test_big_o_nested_loop_addition.py -v

# Run all tests for a module
pytest tests/01_complexity/ -v
```

### 4. Track your progress

```bash
# Run the entire test suite
pytest -v
```

When **all tests pass**, you have completed the course.

## Course Navigator App

A simple Streamlit GUI browses theory lessons, tracks module progress in SQLite, and links to challenges.

```bash
pip install -r requirements-app.txt
streamlit run app/main.py
```

Progress is stored in `data/progress.db` (created on first launch). Mark modules complete as you finish each section.

### Android app (Flet, offline, theory only)

An offline Android navigator mirrors the Streamlit UI but skips coding challenges — browse theory lessons and quizzes, track progress locally.

```bash
pip install -r requirements-flet.txt

# Development (uses repo course content directly)
flet run flet_app/main.py

# Build APK (bundle markdown first, then compile)
python flet_app/prepare_assets.py
flet build apk
```

The APK is written to `build/apk/`. Progress on a device is stored in the app’s private storage (same SQLite schema as the desktop app).

Requires [Android SDK](https://developer.android.com/studio) — run `flet doctor` if the build fails.

## Project Layout

```
.
├── README.md
├── requirements.txt
├── pytest.ini
├── conftest.py
├── shared/                  # Shared ListNode, TreeNode, Graph, TrieNode helpers
├── 01_complexity/
│   ├── README.md
│   ├── theory/
│   ├── quizzes/
│   └── challenges/
├── 02_lists/
│   └── ...
├── tests/
│   ├── 01_complexity/
│   ├── 02_lists/
│   └── ...
├── app/                     # Streamlit course navigator
│   ├── main.py
│   ├── course_loader.py
│   └── database.py
├── flet_app/                # Offline Android navigator (theory + quizzes)
│   ├── main.py
│   ├── config.py
│   └── prepare_assets.py
└── data/                    # progress.db (created by app)
```

## How Challenges Work

- **Complexity challenges (Module 1):** Return Big O notation as a string (e.g. `"O(n^2)"`).
- **Algorithm challenges (Modules 2–9):** Implement the required functions or classes. Signatures and docstrings describe expected behavior.
- **Shared utilities:** Import `ListNode`, `TreeNode`, `Graph`, and `TrieNode` from the `shared` package when needed.

## Tips

1. Read the theory lesson before each challenge group.
2. Analyze time and space complexity of your solution before running tests.
3. Run `pytest` on a single test file while iterating; run the full suite to verify completion.
4. Use the quizzes to confirm conceptual understanding before moving on.

> **Python 3.15+:** Module 09 (*Hashing*) includes a footnote on `frozendict` — a built-in immutable mapping useful as hashable keys in dict/set-based algorithms (e.g. frozen config bundles).

## License

Personal learning use. Adapt and extend as you like.
