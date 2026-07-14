# Graphs Quiz

Test your understanding before tackling the coding challenges. Answers are at the bottom.

---

**1.** A graph G = (V, E) consists of:

- A) Values and indices
- B) Vertices and edges
- C) Nodes and heaps
- D) Keys and hash buckets

---

**2.** In an undirected graph with V vertices, how many times is each edge counted when summing all adjacency-list lengths?

- A) Once
- B) Twice
- C) V times
- D) log V times

---

**3.** Which representation offers O(1) edge-existence queries between vertices u and v?

- A) Adjacency list
- B) Edge list only
- C) Adjacency matrix
- D) Hash map of vertex names

---

**4.** BFS on an unweighted graph finds:

- A) The longest path in the graph
- B) A shortest path measured in number of edges
- C) A minimum spanning tree always
- D) Strongly connected components only

---

**5.** A directed acyclic graph (DAG) is ideal for:

- A) Detecting odd cycles only
- B) Topological ordering of tasks with prerequisites
- C) 2-coloring with BFS only
- D) Floyd-Warshall without modification

---

**6.** A graph is bipartite if and only if (undirected, no self-loops):

- A) It has exactly V − 1 edges
- B) It contains no odd-length cycle
- C) It is strongly connected
- D) All vertices have even degree

---

**7.** DFS cycle detection in a **directed** graph commonly uses:

- A) Parent pointer only
- B) Three colors: white, gray, black
- C) Sorting edges by weight
- D) A min-heap keyed by vertex id

---

**8.** Time complexity of BFS or DFS on an adjacency list is:

- A) O(V²)
- B) O(E log V)
- C) O(V + E)
- D) O(V · E)

---

**9.** A connected undirected graph with no cycles and V vertices has how many edges?

- A) V
- B) V − 1
- C) V + 1
- D) V²

---

**10.** For a sparse graph with millions of vertices and edges, the best default representation is:

- A) Adjacency matrix
- B) Adjacency list
- C) Complete graph embedding
- D) Single global queue

---

## Answers

1. **B** — Graphs are vertices + edges.
2. **B** — Each undirected edge appears in two neighbor lists.
3. **C** — Matrix lookup `M[u][v]` is O(1).
4. **B** — BFS explores by increasing distance in edge count.
5. **B** — Topological sort orders vertices respecting directed edges.
6. **B** — Odd cycles prevent 2-partition; no odd cycles ⟺ bipartite.
7. **B** — Gray node = on recursion stack; gray neighbor = back edge.
8. **C** — Each vertex and edge visited once.
9. **B** — Trees have exactly V − 1 edges.
10. **B** — O(V + E) space vs O(V²) for a matrix.
