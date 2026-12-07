# 06. Analysis of Algorithms

> **Syllabus Unit:** Block 1 Unit 1 | **Rank:** #6 | **Frequency Score:** 100 marks | **Coverage:** 10/10 (100%) | **Importance:** High
> **Coverage:** 7 canonical questions (`Q039–Q045`) from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q039: Define Time Complexity and Space (Storage) Complexity and explain differences with examples :id=q039

🔴 **Very High Priority** • **3x (30 marks)** • *Theory / Comparison / Long Answer*

**💡 Concept in Simple Words:**
Time complexity counts how many steps an algorithm takes as input grows; space complexity counts how much RAM it needs. Memory can be reused once freed, but elapsed CPU time is gone forever.

**📝 Example PQP Question (Jun 2025 Q2(b)):**

What is a time complexity? How does it differ from space complexity? Give an example for each to calculate time complexity and space complexity. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definitions:**
   - **Time Complexity:** Measures the growth rate of primitive computation steps relative to input size $n$.
   - **Space Complexity:** Measures total memory (fixed + variable) required relative to input size $n$.
2. **Comparison Table:**

| Dimension | Time Complexity | Space Complexity |
| :--- | :--- | :--- |
| **Resource Measured** | CPU execution steps / running time | Memory bytes / RAM / tape cells |
| **Reusability** | Elapsed time cannot be reused | Memory can be reused across execution |
| **Failure Mode** | Poor time slows execution | Exceeding RAM prevents execution |
| **Examples** | Linear Search = $O(n)$; Nested loop = $O(n^2)$ | Iterative GCD = $O(1)$; Recursive call stack = $O(n)$ |

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q1(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2021.pdf ':ignore'), [Dec 2022 (Q2(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2022.pdf ':ignore'), [Jun 2025 (Q2(b))](/bca_new/mcs208/pqp/MCS-208_June_2025.pdf ':ignore')

---

### Q040: Explain algorithm properties, Time-and-Space Trade-off, and complexity analysis with examples :id=q040

🟠 **High Priority** • **2x (20 marks)** • *Theory / Long Answer*

**💡 Concept in Simple Words:**
You can often buy speed by spending extra memory (like using a Hash Table or Merge Sort's auxiliary array), or save memory at the cost of slower execution.

**📝 Example PQP Question (Dec 2025 Q1(a)):**

What is an algorithm ? What are its properties? Explain tradeoff between space and time complexity of algorithms. Explain time complexity of linear search algorithm. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Five Properties of an Algorithm:** **Input**, **Output**, **Definiteness** (unambiguous steps), **Effectiveness** (basic executable operations), and **Termination** (finishes in finite steps).
2. **Time-and-Space Trade-off:** Using extra memory (e.g., hash tables, lookup tables, or Merge Sort's $O(n)$ auxiliary array) to achieve faster execution ($O(1)$ lookup or $O(n \log n)$ sort) instead of slower in-place scanning.
3. **Linear Search Time Complexity:** Best = $O(1)$, Average = $(n+1)/2 \rightarrow O(n)$, Worst = $O(n)$.

</div>

> **🗓️ Asked In Papers:** [Dec 2024 (Q1(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2024.pdf ':ignore'), [Dec 2025 (Q1(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2025.pdf ':ignore')

---

### Q041: Define Big-O notation and explain with an example :id=q041

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Numerical / Long Answer*

**📝 Example PQP Question (Jun 2022 Q1(a)):**

What is meant by Big-O notation ? Explain with an example. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Formal Definition:** $f(n) = O(g(n))$ iff there exist positive constants $c$ and $n_0$ such that $0 \le f(n) \le c \cdot g(n)$ for all $n \ge n_0$ (asymptotic upper bound).
2. **Example Proof:** Let $f(n) = n^2 + 3n + 4$. For $n \ge 4$, $3n + 4 \le n^2$, so $f(n) \le 2n^2$. Choosing $c = 2$ and $n_0 = 4$ proves $f(n) = O(n^2)$.

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q1(a))](/bca_new/mcs208/pqp/MCS-208_June_2022.pdf ':ignore')

---

### Q042: Explain various asymptotic notations (Big-O, Omega, Theta) for analysis of algorithms :id=q042

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Mathematical / Long Answer*

**📝 Example PQP Question (Jun 2023 Q1(a)):**

Explain various asymptotic notations for analysis of algorithms. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Big-O ($O$, Upper Bound):** $0 \le f(n) \le c \cdot g(n)$ for all $n \ge n_0$ (worst-case ceiling).
2. **Big-Omega ($\Omega$, Lower Bound):** $0 \le c \cdot g(n) \le f(n)$ for all $n \ge n_0$ (best-case floor).
3. **Big-Theta ($\Theta$, Tight Bound):** $c_1 \cdot g(n) \le f(n) \le c_2 \cdot g(n)$ for all $n \ge n_0$ (exact asymptotic growth, e.g., $\frac{1}{3}n^2 - 4n = \Theta(n^2)$).

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q1(a))](/bca_new/mcs208/pqp/MCS-208_June_2023.pdf ':ignore')

---

### Q043: Define Best Case and Worst Case time complexity with an example :id=q043

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Numerical / Long Answer*

**📝 Example PQP Question (Dec 2023 Q2(b)):**

What is meant by worst case time complexity and best case time complexity? Explain with an example. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definitions:** **Best Case** is the minimum running time over any input of size $n$; **Worst Case** is the maximum running time guaranteeing an upper bound.
2. **Insertion Sort Example:** Already sorted input takes $O(n)$ (Best Case); reverse sorted input takes $O(n^2)$ (Worst Case).
3. **Linear Search Example:** Key at index `0` takes 1 comparison, $O(1)$ (Best Case); key absent or at index `n-1` takes $n$ comparisons, $O(n)$ (Worst Case).

</div>

> **🗓️ Asked In Papers:** [Dec 2023 (Q2(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2023.pdf ':ignore')

---

### Q044: Explain the process of calculation of storage (space) complexity with an example :id=q044

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Numerical / Long Answer*

**📝 Example PQP Question (Jun 2024 Q2(b)):**

Explain the process of calculation of storage complexity with an example. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Calculation Method:** $S(P) = c + S_P(I)$, summing **fixed space** (program instructions, scalar variables, constants) and **variable space** (dynamic allocations plus active recursion stack frames).
2. **Examples:** Iterative Euclid's GCD uses 3 integers (`m, n, t`) giving $O(1)$ space; a linear recursive function of depth $n$ uses $O(n)$ call-stack space.

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q2(b))](/bca_new/mcs208/pqp/MCS-208_June_2024.pdf ':ignore')

---

### Q045: Define algorithm and time complexity; write Binary Search algorithm and calculate its time complexity :id=q045

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Coding / Numerical / Long Answer*

**📝 Example PQP Question (Jun 2026 Q1(a)):**

What is algorithm? Explain the meaning of time complexity of an algorithm. Write binary search algorithm and calculate its time complexity. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definitions:** An **algorithm** is a finite sequence of definite, effective, terminating instructions; **time complexity** tracks step growth vs. input size $n$.
2. **Binary Search Derivation:** Each comparison halves the search interval ($N, N/2, N/4, \dots, 1$). Solving $N / 2^k = 1$ yields $k = \log_2 N$, giving at most $\log_2 N + 1$ iterations, or $O(\log_2 N)$.

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q1(a))](/bca_new/mcs208/pqp/MCS-208_June_2026.pdf ':ignore')
