# 🎯 High-Probability Examination Predictions (MCS-208)

> **Predictive Methodology:** Synthesized from 10 exam papers (Dec 2021 – June 2026), tracking overdue gaps since June 2026, the **Era-2 5-mark fragmentation** (Dec 2025 – Jun 2026), and Block-3/Block-4 syllabus expansion.

---

## 🔴 Tier 1: Overdue High-Frequency Anchors (Gap ≥ 1–4 Sessions)

These workhorse questions skipped June 2026 (or multiple recent sessions) and carry the highest rotation probability:

1. **Bubble Sort Algorithm, Trace & Complexities ([Q011](/bca_new/mcs208/topics/02-searching-and-sorting?id=q011)) — 5x (50 marks), Gap: 1**
   - Skipped June 2026 after appearing in Dec 2021, Jun 2023, Dec 2023, Dec 2024, and Dec 2025. Prepare C code with early-exit `swapped` flag, pass-by-pass trace, and $O(n)$ / $O(n^2)$ / $O(n^2)$ complexity breakdown.
2. **Kruskal's MCST Algorithm ([Q001](/bca_new/mcs208/topics/01-graphs?id=q001)) — 4x (40 marks), Gap: 2**
   - Prim's (`Q004`) ran in both Dec 2025 and Jun 2026, making Kruskal's edge-sorting + cycle-check algorithm (`Union-Find`) the top Graph rotation candidate.
3. **Dijkstra's Single-Source Shortest Path + Negative Edges ([Q003](/bca_new/mcs208/topics/01-graphs?id=q003)) — 3x (30 marks), Gap: 3**
   - Always include edge relaxation, $\Theta(V^2)$ / $O((V+E)\log V)$ complexity, and the 3-node negative-edge failure counterexample.
4. **Multiplication of Two Matrices ([Q034](/bca_new/mcs208/topics/05-arrays-matrices-strings?id=q034)) — 3x (30 marks), Gap: 4**
   - Has skipped 4 consecutive sessions since Jun 2024; write the $m \times n$ by $p \times q$ (`n == p`) triple-loop C code with $O(m \cdot n \cdot q)$ complexity.
5. **Stack Implementation Using Arrays ([Q018](/bca_new/mcs208/topics/03-stacks?id=q018)) — 4x (40 marks), Gap: 1**
   - Skipped Jun 2026 (which tested `isEmpty` for 5 marks); prepare `push`, `pop`, `display`, plus fixed-size overflow vs. $O(1)$ indexing trade-offs.
6. **AVL Tree Properties & Rotations ([Q061](/bca_new/mcs208/topics/09-advanced-trees?id=q061)) — 3x (30 marks), Gap: 2**
   - Prepare diagrammatic LL, RR, LR, and RL rotation examples alongside balance factor rules (`-1, 0, +1`).
7. **Quick Sort Algorithm & Trace ([Q012](/bca_new/mcs208/topics/02-searching-and-sorting?id=q012)) — 3x (30 marks), Gap: 2**
   - Practice first-element pivot partitioning traces and $O(n \log n)$ vs. $O(n^2)$ worst-case conditions.
8. **BFS vs. DFS Differences & Examples ([Q002](/bca_new/mcs208/topics/01-graphs?id=q002)) — 3x (30 marks), Gap: 2**
   - Memorize the Queue vs. Stack comparison table and a 5–6 vertex trace for both traversals.

---

## 🟢 Tier 2: Evergreen Compulsory Lock-Ins (`Q1` Core)

- **Infix to Postfix and Prefix Conversion ([Q017](/bca_new/mcs208/topics/03-stacks?id=q017)) — 7 consecutive sessions (Gap: 0):**
  - Appeared in **every single paper from Dec 2022 through Jun 2026**. Expect another algebraic expression featuring `^` (right-associative) or implicit multiplication `*`, asking for **both Prefix and Postfix**.
- **Time vs. Space Complexity ([Q039](/bca_new/mcs208/topics/06-analysis-of-algorithms?id=q039)) & Asymptotic Notations ([Q042](/bca_new/mcs208/topics/06-analysis-of-algorithms?id=q042)):**
  - Analysis of Algorithms holds **10/10 (100%)** paper coverage and sits primarily in compulsory `Q1`. `Q039` (gap 2) and `Q042` (gap 6) are prime `Q1(a)` candidates.

---

## 🟡 Tier 3: Era-2 Format & Block-3/4 Expansion (5–10 Marks)

With Dec 2025 (14 items) and Jun 2026 (17 items) normalizing 5-mark splits and Block-4 prompts:
- **Hashing & Collision Resolution ([Q069](/bca_new/mcs208/topics/10-hashing?id=q069), [Q070](/bca_new/mcs208/topics/10-hashing?id=q070)):** Modulo hash mapping ($h(k) = k \bmod m$) and Separate Chaining vs. Linear/Quadratic Probing/Double Hashing.
- **Circular Queue vs. Linear Queue ([Q047](/bca_new/mcs208/topics/07-queues?id=q047)) & Circular Linked List ([Q054](/bca_new/mcs208/topics/08-linked-lists?id=q054)):** Both carry a 3-session gap since Dec 2024.
- **B-Tree Order-5 Construction ([Q065](/bca_new/mcs208/topics/09-advanced-trees?id=q065)):** High-value 10-mark numerical; also prepare 5-mark definitions/properties for **Splay Trees**, **AA-Trees**, **Red-Black Trees**, and **Sequential / Direct / Indexed Sequential File Organizations**.

---

## ⚠️ Exam Trap & Paper Anomaly Alerts

1. **Implicit `*` & Unbalanced Parentheses in Infix (`Q017`):** Jun 2023 `(a-b)(c+d)` and Jun 2025 `(a+b)(c+d^e)` omit `*` between parentheses; Jun 2026 had an unbalanced `(`. Always insert implicit `*`, treat `^` as right-associative, and note any parenthesis balancing explicitly.
2. **Jun 2024 `Q1(c)` Typo:** `"Write an association for implementation of Quick Sort"` means **algorithm**—write the standard C-like recursive Quick Sort.
3. **Dec 2025 Diagram Omissions (`Q1(c)` & `Q4(b)`):** Plain-text extraction drops connecting edges in the expression tree and 7-node graph (`A–G`); always inspect the original PDF page.
4. **Dijkstra Negative-Edge Trap (`Q003`):** Never claim Dijkstra handles negative edges—explicitly state that greedy vertex finalization breaks on negative weights and cycles, and prove it with a 3-node counterexample.
