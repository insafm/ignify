# ⚖️ High-Frequency DSA Comparisons (MCS-208)

> **Exam Relevance:** Direct comparative questions appear across `Q1` and `Q2–Q5` in nearly every MCS-208 TEE paper. Structured markdown comparison tables with 4–5 distinct criteria and concrete examples reliably score full marks.

---

## 🧭 Master Comparison Index (10 Repeated Pairs)

| Pair # | Comparison Subject | Primary Module | Key Distinction | Question Link |
| :---: | :--- | :--- | :--- | :---: |
| **01** | **Time Complexity vs. Space Complexity** | [06. Analysis of Algorithms](/bca_new/mcs208/topics/06-analysis-of-algorithms.md) | CPU execution steps (non-reusable) vs. RAM/memory (reusable) | [**Q039**](/bca_new/mcs208/topics/06-analysis-of-algorithms?id=q039) |
| **02** | **Breadth First Search (BFS) vs. Depth First Search (DFS)** | [01. Graphs](/bca_new/mcs208/topics/01-graphs.md) | Queue (FIFO) level-order vs. Stack (LIFO) backtracking | [**Q002**](/bca_new/mcs208/topics/01-graphs?id=q002) |
| **03** | **General Tree vs. Binary Tree** | [04. Trees](/bca_new/mcs208/topics/04-trees.md) | Any degree $\ge 0$, unordered vs. max 2 ordered children | [**Q023**](/bca_new/mcs208/topics/04-trees?id=q023) |
| **04** | **Circular Queue vs. Linear Queue** | [07. Queues](/bca_new/mcs208/topics/07-queues.md) | Modulo wrap-around reusing slots vs. false overflow | [**Q047**](/bca_new/mcs208/topics/07-queues?id=q047) |
| **05** | **Row-Major vs. Column-Major Array Representation** | [05. Arrays & Matrices](/bca_new/mcs208/topics/05-arrays-matrices-strings.md) | Row-by-row (`C/C++`) vs. column-by-column (`Fortran/MATLAB`) | [**Q035**](/bca_new/mcs208/topics/05-arrays-matrices-strings?id=q035) |
| **06** | **Time-and-Space Trade-off** | [06. Analysis of Algorithms](/bca_new/mcs208/topics/06-analysis-of-algorithms.md) | Extra memory for $O(1)$/$O(n \log n)$ speed vs. $O(1)$ in-place space | [**Q040**](/bca_new/mcs208/topics/06-analysis-of-algorithms?id=q040) |
| **07** | **Linear Search vs. Binary Search** | [02. Searching & Sorting](/bca_new/mcs208/topics/02-searching-and-sorting.md) | $O(n)$ sequential scan (any list) vs. $O(\log n)$ halving (sorted) | [**Q016**](/bca_new/mcs208/topics/02-searching-and-sorting?id=q016) |
| **08** | **Dequeue vs. Standard Queue** | [07. Queues](/bca_new/mcs208/topics/07-queues.md) | Insert/delete at both ends vs. strict FIFO (rear in, front out) | [**Q049**](/bca_new/mcs208/topics/07-queues?id=q049) |
| **09** | **Binary Search Tree (BST) vs. Binary Tree** | [09. Advanced Trees](/bca_new/mcs208/topics/09-advanced-trees.md) | `Left < Root < Right` invariant ($O(\log n)$) vs. unordered ($O(n)$) | [**Q064**](/bca_new/mcs208/topics/09-advanced-trees?id=q064) |
| **10** | **Best Case vs. Worst Case Time Complexity** | [06. Analysis of Algorithms](/bca_new/mcs208/topics/06-analysis-of-algorithms.md) | Minimum steps on ideal input vs. upper bound on adversarial input | [**Q043**](/bca_new/mcs208/topics/06-analysis-of-algorithms?id=q043) |

---

## 📝 Canonical Comparison Guides

### ⚖️ 1. Time Complexity vs. Space (Storage) Complexity
[**Q039**](/bca_new/mcs208/topics/06-analysis-of-algorithms?id=q039) • **Asked 3 times (30 marks)** • *Dec 2021 Q1(a), Dec 2022 Q2(b), Jun 2025 Q2(b)*

| Dimension | Time Complexity | Space (Storage) Complexity |
| :--- | :--- | :--- |
| **Resource Measured** | CPU execution steps / running time as $f(n)$ | Memory bytes / RAM / stack frames as $S(n)$ |
| **Reusability** | Elapsed CPU time cannot be reused | Memory cells can be reused across execution |
| **Failure Mode** | Poor time slows execution (timeout) | Exceeding RAM causes crash / stack overflow |
| **Components** | Loop iterations, recursive call counts | Fixed space (code, constants) + variable space (heap, stack) |
| **Examples** | Linear Search = $O(n)$; Bubble Sort = $O(n^2)$ | Iterative GCD = $O(1)$; Recursive DFS = $O(V)$ |

---

### ⚖️ 2. Breadth First Search (BFS) vs. Depth First Search (DFS)
[**Q002**](/bca_new/mcs208/topics/01-graphs?id=q002) • **Asked 3 times (30 marks)** • *Dec 2022 Q5(a), Jun 2023 Q4(b), Jun 2025 Q2(a)*

| Parameter | Breadth First Search (BFS) | Depth First Search (DFS) |
| :--- | :--- | :--- |
| **Data Structure** | Queue (FIFO) | Stack (LIFO) / Recursion |
| **Traversal Strategy** | Level-order (nearest neighbors first) | Depth-first along a branch, then backtrack |
| **Shortest Path** | Finds shortest path in unweighted graphs | Does not guarantee shortest path |
| **Time Complexity** | $O(V + E)$ (Adj. List) / $O(V^2)$ (Adj. Matrix) | $O(V + E)$ (Adj. List) / $O(V^2)$ (Adj. Matrix) |
| **Applications** | Shortest path (unweighted), broadcasting | Cycle detection, topological sort, SCCs |

---

### ⚖️ 3. General Tree vs. Binary Tree
[**Q023**](/bca_new/mcs208/topics/04-trees?id=q023) • **Asked 3 times (30 marks)** • *Dec 2021 Q2(b), Dec 2022 Q3(b), Dec 2023 Q3(b)*

| Feature | General Tree | Binary Tree |
| :--- | :--- | :--- |
| **Node Degree** | Any number ($\ge 0$) of children per node | At most 2 children (`left` and `right`) |
| **Empty Tree** | Cannot be empty under strict rooted definition | Can be empty (`NULL`) |
| **Child Ordering** | Children form an unordered set | Left and right children are distinct and ordered |
| **Conversion** | Converted to Binary Tree via Left-Child / Right-Sibling rule | Directly supports Inorder, Preorder, Postorder |

---

### ⚖️ 4. Circular Queue vs. Linear Queue
[**Q047**](/bca_new/mcs208/topics/07-queues?id=q047) • **Asked 2 times (20 marks)** • *Dec 2021 Q5(a), Dec 2024 Q3(b)*

| Feature | Linear Queue | Circular Queue |
| :--- | :--- | :--- |
| **Space Utilization** | Poor (vacated front slots cannot be reused) | Efficient (reuses vacated front slots via wrap-around) |
| **Full Condition** | `rear == MAX - 1` (false overflow possible) | `(rear + 1) % MAX == front` |
| **Pointer Update** | `rear++`, `front++` | `rear = (rear + 1) % MAX`, `front = (front + 1) % MAX` |
| **Memory Layout** | Straight linear segment | Logical ring buffer over fixed array |

---

### ⚖️ 5. Row-Major vs. Column-Major Array Representation
[**Q035**](/bca_new/mcs208/topics/05-arrays-matrices-strings?id=q035) • **Asked 2 times (20 marks)** • *Jun 2023 Q2(b), Dec 2025 Q3(a)*

| Feature | Row-Major Order | Column-Major Order |
| :--- | :--- | :--- |
| **Storage Order** | Elements stored row by row | Elements stored column by column |
| **Languages** | C, C++, Python, Java | Fortran, MATLAB, R |
| **Address Formula** ($M \times N$, 0-indexed) | $\text{Loc}(A[i][j]) = B + w \cdot (i \cdot N + j)$ | $\text{Loc}(A[i][j]) = B + w \cdot (j \cdot M + i)$ |
| **Example (`[[a,b,c],[d,e,f]]`)** | `{a, b, c, d, e, f}` | `{a, d, b, e, c, f}` |

---

### ⚖️ 6. Linear Search vs. Binary Search
[**Q016**](/bca_new/mcs208/topics/02-searching-and-sorting?id=q016) • **Asked 1 time (10 marks)** • *Jun 2022 Q3(b)*

| Parameter | Linear Search | Binary Search |
| :--- | :--- | :--- |
| **Precondition** | Works on unsorted or sorted arrays | Requires strictly sorted array |
| **Mechanism** | Sequential element-by-element scan | Divide-and-conquer midpoint halving |
| **Worst-Case Time** | $O(n)$ ($n$ comparisons) | $O(\log_2 n)$ ($\approx \log_2 n$ comparisons) |
| **Best Use Case** | Small lists or single unsorted lookup | Large, frequently queried static datasets |

---

### ⚖️ 7. Dequeue vs. Standard Queue
[**Q049**](/bca_new/mcs208/topics/07-queues?id=q049) • **Asked 1 time (10 marks)** • *Jun 2022 Q5(a)*

| Feature | Standard Queue | Dequeue (Double-Ended Queue) |
| :--- | :--- | :--- |
| **Insertion / Deletion** | Insert at `rear` only; delete at `front` only | Insert and delete at **both** `front` and `rear` |
| **Discipline** | Strict FIFO | Generalizes both FIFO (Queue) and LIFO (Stack) |
| **Variants** | Linear, Circular, Priority | Input-restricted and Output-restricted |

---

### ⚖️ 8. Binary Search Tree (BST) vs. Binary Tree
[**Q064**](/bca_new/mcs208/topics/09-advanced-trees?id=q064) • **Asked 1 time (10 marks)** • *Dec 2023 Q4(a)*

| Parameter | Binary Tree | Binary Search Tree (BST) |
| :--- | :--- | :--- |
| **Ordering Rule** | No ordering constraint on node keys | `Left < Root < Right` invariant at every node |
| **Search Complexity** | $O(n)$ (full traversal required) | $O(h)$ ($O(\log n)$ balanced, $O(n)$ skewed) |
| **Inorder Traversal** | Arbitrary sequence | Strictly sorted ascending sequence |
| **Primary Use** | Expression trees, hierarchical data | Fast dynamic lookup, insertion, and sorting |

---

### ⚖️ 9. Best Case vs. Worst Case Time Complexity
[**Q043**](/bca_new/mcs208/topics/06-analysis-of-algorithms?id=q043) • **Asked 1 time (10 marks)** • *Dec 2023 Q2(b)*

| Parameter | Best Case Time Complexity | Worst Case Time Complexity |
| :--- | :--- | :--- |
| **Definition** | Minimum steps over any input of size $n$ | Maximum steps over any input of size $n$ |
| **Asymptotic Bound** | Typically expressed with $\Omega$ | Typically expressed with $O$ (upper bound guarantee) |
| **Insertion Sort Example** | $O(n)$ (already sorted input) | $O(n^2)$ (reverse sorted input) |
| **Linear Search Example** | $O(1)$ (target at index `0`) | $O(n)$ (target absent or at index `n-1`) |
