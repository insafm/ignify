# 01. Graphs

> **Syllabus Unit:** Block 3 Unit 8 | **Rank:** #1 | **Frequency Score:** 185 marks | **Coverage:** 10/10 (100%) | **Importance:** Very High
> **Coverage:** 10 canonical questions (`Q001–Q010`) from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q001: Write and explain Kruskal's algorithm to find Minimum Cost Spanning Tree (MCST) :id=q001

🔴 **Very High Priority** • **4x (40 marks)** • *Coding / Long Answer*

**💡 Concept in Simple Words:**
Imagine connecting 6 cities with fiber-optic cables as cheaply as possible. Sort every possible cable from cheapest to most expensive, and keep adding the next cheapest cable *only if* it connects two cities that aren't already linked (no loops!).

**📝 Example PQP Question (Jun 2025 Q4(a)):**

Explain Kruskal's algorithm for finding minimum cost spanning tree in a graph with the help of an example. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Core Principle:** Kruskal's algorithm is a greedy algorithm that initializes a forest of $n$ single-vertex trees and repeatedly adds the lowest-weight edge connecting two distinct trees (avoiding cycles) until $n - 1$ edges are chosen.
2. **Algorithm Steps:**
   - **Step 1:** Place each vertex $v \in V$ in its own disjoint set (`MakeSet(v)`).
   - **Step 2:** Sort all edges $E$ in non-decreasing order of weight (or insert into a min-priority queue).
   - **Step 3:** For each edge $(u, v)$ in sorted order:
     - If `Find(u) != Find(v)`: add $(u, v)$ to `MCST` and perform `Union(u, v)`.
     - Else: discard $(u, v)$ to prevent a cycle.
   - **Step 4:** Stop when `MCST` contains $|V| - 1$ edges.
3. **C-Style Pseudocode:**
```c
void kruskalMCST(int n, int E, Edge edges[]) {
    sortEdgesByWeight(edges, E);
    for (int i = 0; i < n; i++) parent[i] = i; // MakeSet
    int count = 0, totalCost = 0;
    for (int i = 0; i < E && count < n - 1; i++) {
        int uRoot = find(edges[i].u);
        int vRoot = find(edges[i].v);
        if (uRoot != vRoot) {
            printf("(%d, %d) weight=%d\n", edges[i].u, edges[i].v, edges[i].w);
            totalCost += edges[i].w;
            parent[uRoot] = vRoot; // Union
            count++;
        }
    }
    printf("Total MCST Cost = %d\n", totalCost);
}
```
4. **Example Trace:** On a 5-vertex graph with sorted edges `(A,B)=1`, `(C,D)=2`, `(B,C)=3`, `(A,C)=4`, `(B,D)=5`, `(D,E)=6`: pick `(A,B)=1`, `(C,D)=2`, `(B,C)=3`; reject `(A,C)=4` and `(B,D)=5` (cycles); pick `(D,E)=6`. Total MCST weight = $1 + 2 + 3 + 6 = 12$.
5. **Time Complexity:** $O(E \log E)$ or $O(E \log V)$ using Union-Find.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q3(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2021.pdf ':ignore'), [Jun 2023 (Q4(a))](/bca_new/mcs208/pqp/MCS-208_June_2023.pdf ':ignore'), [Dec 2023 (Q4(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2023.pdf ':ignore'), [Jun 2025 (Q4(a))](/bca_new/mcs208/pqp/MCS-208_June_2025.pdf ':ignore')

---

### Q002: Explain Breadth First Search (BFS) and Depth First Search (DFS) and differentiate between them :id=q002

🔴 **Very High Priority** • **3x (30 marks)** • *Theory / Comparison / Long Answer*

**💡 Concept in Simple Words:**
BFS explores a graph like ripples in a pond—visiting every immediate neighbor before moving outward (using a Queue). DFS explores like solving a maze—walking down one corridor as far as possible before backtracking (using a Stack).

**📝 Example PQP Question (Jun 2025 Q2(a)):**

What is Depth First Search (DFS)? How does it differ from Breadth First Search (BFS)? Give examples for DFS and BFS. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **BFS:** Traverses level-by-level from source $s$ using a **Queue (FIFO)**, visiting all unvisited neighbors before advancing deeper.
2. **DFS:** Explores as deep as possible along each branch before backtracking using a **Stack (LIFO)** / Recursion, analogous to Preorder tree traversal.
3. **Comparison Table:**

| Parameter | Breadth First Search (BFS) | Depth First Search (DFS) |
| :--- | :--- | :--- |
| **Data Structure** | Queue (FIFO) | Stack (LIFO) / Recursion |
| **Traversal Strategy** | Level-order (nearest neighbors first) | Depth-first with backtracking |
| **Shortest Path** | Finds shortest path in unweighted graphs | Does not guarantee shortest path |
| **Time Complexity** | $O(V + E)$ (Adj. List) / $O(V^2)$ (Adj. Matrix) | $O(V + E)$ (Adj. List) / $O(V^2)$ (Adj. Matrix) |
| **Applications** | Unweighted shortest path, level traversal | Cycle detection, topological sort, SCCs |

4. **Example Trace:** For graph `A-B`, `A-C`, `B-D`, `C-E` starting at `A`:
   - **BFS Order:** `A -> B -> C -> D -> E` (queue processes level 1 `{B, C}` before level 2 `{D, E}`).
   - **DFS Order:** `A -> B -> D -> C -> E` (follows branch `A->B->D` completely before backtracking to `C`).

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q5(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2022.pdf ':ignore'), [Jun 2023 (Q4(b))](/bca_new/mcs208/pqp/MCS-208_June_2023.pdf ':ignore'), [Jun 2025 (Q2(a))](/bca_new/mcs208/pqp/MCS-208_June_2025.pdf ':ignore')

---

### Q003: Write and explain Dijkstra's Single Source Shortest Path algorithm including negative edge costs :id=q003

🔴 **Very High Priority** • **3x (30 marks)** • *Coding / Theory / Long Answer*

**💡 Concept in Simple Words:**
Dijkstra's algorithm finds the shortest route from a starting city to all other cities by always locking in the closest unvisited city and checking if going *through* it offers a shorter shortcut to its neighbors. However, if a road has a *negative* cost (a toll refund), locking in a city early can miss a cheaper route later!

**📝 Example PQP Question (Dec 2024 Q5(a)):**

Describe Dijkstra's algorithm for finding the shortest path in a weighted graph. How does it manage graph with negative edge costs? Explain with the help of an example. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Core Concept:** Greedy single-source shortest path algorithm for weighted directed graphs with **non-negative edge weights ($w(u, v) \ge 0$)**, built on **edge relaxation**.
2. **Data Structures:** Distance array `d[v]` (`d[s] = 0`, all others `INF`), predecessor array `pi[v]`, finalized set `S`, and candidate set `Q = V - S`.
3. **Algorithm & Relaxation Step:**
```c
void dijkstra(int n, int w[MAX][MAX], int src) {
    int d[MAX], visited[MAX] = {0};
    for (int i = 0; i < n; i++) d[i] = INF;
    d[src] = 0;
    for (int count = 0; count < n; count++) {
        int u = extractMin(d, visited, n); // unvisited vertex with min d[u]
        visited[u] = 1;
        for (int v = 0; v < n; v++) {
            if (!visited[v] && w[u][v] != INF && d[u] + w[u][v] < d[v]) {
                d[v] = d[u] + w[u][v]; // Edge relaxation
            }
        }
    }
}
```
4. **Negative Edge Costs:** Dijkstra's algorithm **fails on negative edge weights** (and fails completely on negative-weight cycles, where path cost drops toward $-\infty$) because finalizing vertex $u$ into `S` assumes `d[u]` can never be improved later via a negative-weight path.
   - **3-Node Counterexample:** Source `S` with edges `S -> A` (cost `5`), `S -> B` (cost `2`), `A -> B` (cost `-4`). Dijkstra finalizes `B` first with `d[B] = 2`, missing the true shorter path `S -> A -> B` of cost `5 + (-4) = 1`.
5. **Complexity:** $\Theta(V^2)$ with array scan; $O((V + E)\log V)$ with a min-heap.

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q4(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2022.pdf ':ignore'), [Jun 2024 (Q5(b))](/bca_new/mcs208/pqp/MCS-208_June_2024.pdf ':ignore'), [Dec 2024 (Q5(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2024.pdf ':ignore')

---

### Q004: Define Spanning Tree, write and explain Prim's algorithm for MCST, and list applications :id=q004

🔴 **Very High Priority** • **3x (30 marks)** • *Theory / Coding / Long Answer*

**💡 Concept in Simple Words:**
Unlike Kruskal's (which picks cheap edges anywhere), Prim's algorithm grows a single tree outward from one starting node—always grabbing the cheapest cable that connects an already-connected city to a new city.

**📝 Example PQP Question (Dec 2025 Q5(c)):**

What is spanning tree? Write and explain Prim's algorithm to find minimum cost spanning tree. Also, write the applications of spanning tree. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Spanning Tree:** A connected, acyclic subgraph of $G = (V, E)$ containing all $|V|$ vertices and exactly $|V| - 1$ edges.
2. **Prim's Algorithm:** Starts from an arbitrary root vertex in tree set $T$ and repeatedly adds the minimum-weight edge connecting a vertex in $T$ to a vertex in $V - T$ until all $n$ vertices are connected.
```c
void primMCST(int n, int cost[MAX][MAX]) {
    int selected[MAX] = {0}, edgeCount = 0, minCost = 0;
    selected[0] = 1;
    while (edgeCount < n - 1) {
        int min = INF, u = 0, v = 0;
        for (int i = 0; i < n; i++) {
            if (selected[i]) {
                for (int j = 0; j < n; j++) {
                    if (!selected[j] && cost[i][j] < min) {
                        min = cost[i][j]; u = i; v = j;
                    }
                }
            }
        }
        printf("Edge (%d, %d) weight=%d\n", u, v, min);
        minCost += min;
        selected[v] = 1;
        edgeCount++;
    }
}
```
3. **Complexity:** $O(V^2)$ with an adjacency matrix; $O(E \log V)$ with a binary heap (more efficient than Kruskal's on dense graphs).
4. **Applications:**
   - Minimum-wire electronic circuit pin connection ($n - 1$ wires).
   - Telecommunications, power-grid, and road network cabling at minimum cost.
   - Independent circuit equation generation in electrical network analysis.

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q4(b))](/bca_new/mcs208/pqp/MCS-208_June_2024.pdf ':ignore'), [Dec 2025 (Q5(c))](/bca_new/mcs208/pqp/MCS-208_Dec_2025.pdf ':ignore'), [Jun 2026 (Q5(c))](/bca_new/mcs208/pqp/MCS-208_June_2026.pdf ':ignore')

---

### Q005: Define Depth First Search (DFS) and write or explain its algorithm with an example :id=q005

🟠 **High Priority** • **2x (15 marks)** • *Coding / Short Answer*

**💡 Concept in Simple Words:**
Visit a vertex, mark it as seen, and immediately dive into its first unvisited neighbor—recursing until you hit a dead end and backtrack.

**📝 Example PQP Question (Jun 2026 Q2(a)):**

Write algorithm for Depth First Search. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definition:** Recursive graph traversal that visits a vertex, marks it visited, and recursively explores each unvisited adjacent vertex before backtracking.
2. **C-Style Recursive Algorithm:**
```c
void DFS(int v, int n, int adj[MAX][MAX], int visited[]) {
    visited[v] = 1;
    printf("%d ", v);
    for (int w = 0; w < n; w++) {
        if (adj[v][w] == 1 && !visited[w])
            DFS(w, n, adj, visited);
    }
}
```
3. **Complexity:** $O(V^2)$ for adjacency matrix; $O(V + E)$ for adjacency list.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q4(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2021.pdf ':ignore'), [Jun 2026 (Q2(a))](/bca_new/mcs208/pqp/MCS-208_June_2026.pdf ':ignore')

---

### Q006: Define Minimum Cost Spanning Tree (MCST) and explain how to find it :id=q006

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Long Answer*

**💡 Concept in Simple Words:**
An MCST connects every node in a weighted graph with zero cycles while keeping the total sum of edge weights as small as possible.

**📝 Example PQP Question (Jun 2022 Q3(a)):**

What is meant by Minimum Cost Spanning Tree (MCST)? How can you find it ? (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **MCST Definition:** A **Spanning Tree** of a connected, undirected graph $G = (V, E)$ is a connected, acyclic subgraph containing all $|V|$ vertices and exactly $|V| - 1$ edges. A **Minimum Cost Spanning Tree (MCST)** is a spanning tree whose sum of edge weights is the smallest among all possible spanning trees of $G$.
2. **Methods to Find MCST:**
   - **Kruskal's Algorithm ($O(E \log E)$):**
     1. Sort all edges in non-decreasing order of weight.
     2. Initialize each vertex as its own disjoint component.
     3. Pick the cheapest edge $(u, v)$; if $u$ and $v$ belong to different components (no cycle formed), add $(u, v)$ to the MCST and merge their components.
     4. Repeat until $|V| - 1$ edges are selected.
   - **Prim's Algorithm ($O(V^2)$ or $O(E \log V)$):**
     1. Start with an arbitrary root vertex in tree set $T$.
     2. Repeatedly select the minimum-weight edge connecting a vertex in $T$ to a vertex in $V - T$.
     3. Add the chosen vertex and edge to $T$ until all $|V|$ vertices are included.
3. **Example:** For a 4-vertex graph with edges `(A,B)=1`, `(B,C)=2`, `(C,D)=3`, `(A,D)=4`, `(A,C)=5`, both algorithms select `(A,B)=1`, `(B,C)=2`, `(C,D)=3`, giving a minimum total cost of $1 + 2 + 3 = 6$.

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q3(a))](/bca_new/mcs208/pqp/MCS-208_June_2022.pdf ':ignore')

---

### Q007: Define Breadth-First Search (BFS) and explain it with an example :id=q007

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Coding / Long Answer*

**💡 Concept in Simple Words:**
Enqueue the starting node, then repeatedly dequeue a node and enqueue all of its unvisited neighbors so nodes are visited strictly layer by layer.

**📝 Example PQP Question (Jun 2022 Q4(b)):**

What is Breadth-First Search ? Explain it with an example. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definition:** Breadth-First Search (BFS) is a level-order graph traversal algorithm that visits all immediate neighbors of a starting vertex before moving to nodes two edges away, using a **Queue (FIFO)**.
2. **C-Style Algorithm:**
```c
void BFS(int start, int n, int adj[MAX][MAX]) {
    int visited[MAX] = {0}, q[MAX], front = 0, rear = -1;
    visited[start] = 1;
    q[++rear] = start;
    while (front <= rear) {
        int u = q[front++];
        printf("%d ", u);
        for (int v = 0; v < n; v++) {
            if (adj[u][v] == 1 && !visited[v]) {
                visited[v] = 1;
                q[++rear] = v;
            }
        }
    }
}
```
3. **Step-by-Step Example:** Consider undirected graph with edges `0-1`, `0-2`, `1-3`, `1-4`, `2-4` starting at `0`:
   - **Init:** Visit `0`, Queue = `[0]`.
   - **Dequeue `0`:** Visit unvisited neighbors `1, 2` $\rightarrow$ Queue = `[1, 2]`.
   - **Dequeue `1`:** Visit unvisited neighbors `3, 4` $\rightarrow$ Queue = `[2, 3, 4]`.
   - **Dequeue `2`:** Neighbor `4` already visited $\rightarrow$ Queue = `[3, 4]`.
   - **Dequeue `3`, `4`:** No unvisited neighbors $\rightarrow$ Queue empty, stop.
   - **Final BFS Order:** `0 -> 1 -> 2 -> 3 -> 4`.
4. **Complexity:** $O(V + E)$ (adjacency list) or $O(V^2)$ (adjacency matrix).

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q4(b))](/bca_new/mcs208/pqp/MCS-208_June_2022.pdf ':ignore')

---

### Q008: Write All Pairs Shortest Paths (Floyd-Warshall) algorithm :id=q008

🟡 **Medium Priority** • **1x (10 marks)** • *Coding / Long Answer*

**💡 Concept in Simple Words:**
Instead of finding shortest paths from just one city, Floyd-Warshall builds a full distance table between *every* pair of cities by testing whether routing through an intermediate city $k$ is shorter.

**📝 Example PQP Question (Dec 2023 Q5(b)):**

Write all pairs shortest paths algorithm. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Principle:** Dynamic programming algorithm testing every vertex $k \in \{0 \dots N-1\}$ as an intermediate vertex between every pair $(i, j)$.
2. **Recurrence:** $D^{(k)}[i][j] = \min\big(D^{(k-1)}[i][j],\; D^{(k-1)}[i][k] + D^{(k-1)}[k][j]\big)$
3. **C-Style Algorithm:**
```c
void floydWarshall(int D[MAX][MAX], int N) {
    for (int k = 0; k < N; k++) {
        for (int i = 0; i < N; i++) {
            for (int j = 0; j < N; j++) {
                if (D[i][k] + D[k][j] < D[i][j])
                    D[i][j] = D[i][k] + D[k][j];
            }
        }
    }
}
```
4. **Time Complexity:** $\Theta(N^3)$; **Space Complexity:** $\Theta(N^2)$.

</div>

> **🗓️ Asked In Papers:** [Dec 2023 (Q5(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2023.pdf ':ignore')

---

### Q009: Define Graph and write adjacency matrix representation of the given graph :id=q009

🟡 **Medium Priority** • **1x (5 marks)** • *Theory / Diagram / Short Answer*

**💡 Concept in Simple Words:**
An adjacency matrix is an $n \times n$ grid where cell $(i, j)$ is `1` if there is a direct edge from vertex $i$ to vertex $j$, and `0` otherwise.

**📝 Example PQP Question (Dec 2025 Q4(b)):**

What is graph? Write adjacency matrix representation of the following graph: (5 marks)  
*(Undirected graph with vertices `A, B, C, D, E, F, G` and edges `A–B`, `A–D`, `B–E`, `D–E`, `E–C`, `C–F`, `C–G`, `F–G`.)*

<div class="q-example-answer">

**✅ Answer:**

1. **Graph Definition:** $G = (V, E)$ consisting of a finite set of vertices $V$ and edges $E \subseteq V \times V$.
2. **Adjacency Matrix:** An $n \times n$ matrix $M$ where $M[i][j] = 1$ if $(i, j) \in E$, and $0$ otherwise; symmetric ($M = M^T$) for undirected graphs. Space complexity is $O(V^2)$.
3. **7 × 7 Adjacency Matrix for the Given Graph:**

| | **A** | **B** | **C** | **D** | **E** | **F** | **G** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **A** | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| **B** | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| **C** | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| **D** | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| **E** | 0 | 1 | 1 | 1 | 0 | 0 | 0 |
| **F** | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| **G** | 0 | 0 | 1 | 0 | 0 | 1 | 0 |

</div>

> **🗓️ Asked In Papers:** [Dec 2025 (Q4(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2025.pdf ':ignore')

---

### Q010: Define Graph and explain adjacency list representation of a graph with an example :id=q010

🟡 **Medium Priority** • **1x (5 marks)** • *Theory / Diagram / Short Answer*

**💡 Concept in Simple Words:**
Instead of storing a huge $n \times n$ grid mostly full of zeros, an adjacency list gives each vertex a short linked list containing *only* its actual neighbors.

**📝 Example PQP Question (Jun 2026 Q3(b)):**

What is graph? Explain adjacency list representation of a graph with an example. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Graph:** $G = (V, E)$ consisting of a finite set of vertices $V$ and edges $E$.
2. **Adjacency List:** An array `adj[]` of $|V|$ linked lists where `adj[u]` lists all vertices $v$ adjacent to $u$ ($(u, v) \in E$).
3. **Space & Example:** Uses $O(V + E)$ space (directed) or $O(V + 2E)$ (undirected), saving memory over $O(V^2)$ matrices on sparse graphs. For edges `(0,1)`, `(0,2)`, `(1,2)`:
   - `adj[0] -> 1 -> 2 -> NULL`
   - `adj[1] -> 0 -> 2 -> NULL`
   - `adj[2] -> 0 -> 1 -> NULL`

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q3(b))](/bca_new/mcs208/pqp/MCS-208_June_2026.pdf ':ignore')
