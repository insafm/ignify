# 05. Arrays, Matrices, and Strings

> **Syllabus Unit:** Block 1 Unit 2 | **Rank:** #5 | **Frequency Score:** 120 marks | **Coverage:** 9/10 (90%) | **Importance:** High
> **Coverage:** 6 canonical questions (`Q033–Q038`) from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q033: Define arrays or structures and write an algorithm for addition of two matrices :id=q033

🔴 **Very High Priority** • **3x (30 marks)** • *Theory / Coding / Long Answer*

**💡 Concept in Simple Words:**
Two matrices can only be added if they have the exact same dimensions (`r1 == r2` and `c1 == c2`). Simply loop through each row and column and add corresponding cells: `C[i][j] = A[i][j] + B[i][j]`.

**📝 Example PQP Question (Jun 2025 Q1(a)):**

What are arrays? Write an algorithm for addition of two matrices. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definitions:** An **array** is a finite ordered collection of homogeneous elements stored in contiguous memory; a **structure (`struct`)** groups heterogeneous fields under one composite name.
2. **Precondition:** Verify `r1 == r2 && c1 == c2`.
3. **C-Style Algorithm ($\Theta(r \times c)$):**
```c
void addMatrices(int A[MAX][MAX], int B[MAX][MAX], int C[MAX][MAX], int r, int c) {
    for (int i = 0; i < r; i++) {
        for (int j = 0; j < c; j++) {
            C[i][j] = A[i][j] + B[i][j];
        }
    }
}
```

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q4(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2021.pdf ':ignore'), [Jun 2023 (Q1(b))](/bca_new/mcs208/pqp/MCS-208_June_2023.pdf ':ignore'), [Jun 2025 (Q1(a))](/bca_new/mcs208/pqp/MCS-208_June_2025.pdf ':ignore')

---

### Q034: Define arrays and write an algorithm for multiplication of two matrices :id=q034

🔴 **Very High Priority** • **3x (30 marks)** • *Theory / Coding / Long Answer*

**💡 Concept in Simple Words:**
To multiply `A[m][n]` by `B[p][q]`, the inner dimensions must match (`n == p`). Each cell `C[i][j]` is the dot product of row `i` of `A` and column `j` of `B` using a triple nested loop.

**📝 Example PQP Question (Jun 2024 Q1(b)):**

Write an algorithm for multiplication of two matrices. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Precondition:** For `A[m][n]` and `B[p][q]`, require `n == p`; output matrix `C` has order `m × q`.
2. **C-Style Algorithm ($O(m \cdot n \cdot q)$, or $O(n^3)$ for $n \times n$):**
```c
void multiplyMatrices(int A[MAX][MAX], int B[MAX][MAX], int C[MAX][MAX], int m, int n, int q) {
    for (int i = 0; i < m; i++) {
        for (int j = 0; j < q; j++) {
            C[i][j] = 0;
            for (int k = 0; k < n; k++)
                C[i][j] += A[i][k] * B[k][j];
        }
    }
}
```

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q4(a))](/bca_new/mcs208/pqp/MCS-208_June_2022.pdf ':ignore'), [Dec 2022 (Q1(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2022.pdf ':ignore'), [Jun 2024 (Q1(b))](/bca_new/mcs208/pqp/MCS-208_June_2024.pdf ':ignore')

---

### Q035: Explain Row-Major and Column-Major representations of arrays with differences and examples :id=q035

🟠 **High Priority** • **2x (20 marks)** • *Theory / Numerical / Long Answer*

**💡 Concept in Simple Words:**
RAM is a 1D strip of bytes, so a 2D table must be flattened—either laying out one full row after another (**Row-Major**, like C) or one full column after another (**Column-Major**, like Fortran).

**📝 Example PQP Question (Dec 2025 Q3(a)):**

What is array ? Explain row major and column major representations of array with examples. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Row-Major Order (C/C++):** Stores elements row by row. For a 0-indexed $M \times N$ array with base $B$ and element size $w$:
   $$\text{Loc}(A[i][j]) = B + w \cdot (i \cdot N + j)$$
2. **Column-Major Order (Fortran/MATLAB):** Stores elements column by column:
   $$\text{Loc}(A[i][j]) = B + w \cdot (j \cdot M + i)$$
3. **Example (`2 × 3` array `[[a, b, c], [d, e, f]]`):**
   - **Row-Major:** `{a, b, c, d, e, f}`
   - **Column-Major:** `{a, d, b, e, c, f}`

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q2(b))](/bca_new/mcs208/pqp/MCS-208_June_2023.pdf ':ignore'), [Dec 2025 (Q3(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2025.pdf ':ignore')

---

### Q036: Define Sparse Matrix and explain efficient memory storage using 3-tuple representation with example :id=q036

🟠 **High Priority** • **2x (20 marks)** • *Theory / Numerical / Long Answer*

**💡 Concept in Simple Words:**
If 95% of a huge matrix is zeros, storing all those zeros wastes RAM. A **3-tuple** table only records `(row, col, value)` for the non-zero entries.

**📝 Example PQP Question (Jun 2026 Q3(a)):**

What is sparse matrix ? Explain how sparse matrix can be stored in memory for efficient performance, using an example. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Sparse Matrix:** A matrix in which the vast majority of elements are `0` (e.g., diagonal, triangular, and tridiagonal matrices). Storing all zeros wastes memory and CPU cycles.
2. **3-Tuple (Triplet) Storage:** Stores only non-zero entries in a $(k+1) \times 3$ table:
   - **Row 0:** `(Total Rows, Total Columns, k non-zero count)`
   - **Rows 1 to $k$:** `(Row Index, Column Index, Value)`
3. **Concrete Example (`4 × 5` Sparse Matrix with `k = 4` non-zero values):**

```text
Matrix A (4 x 5):              3-Tuple Table (5 x 3):
  0  0  3  0  4                | Row | Col | Val |
  0  0  5  7  0                |  4  |  5  |  4  |  <- Header (4 rows, 5 cols, 4 non-zeros)
  0  0  0  0  0                |  0  |  2  |  3  |
  0  2  6  0  0  (if 2->0)     |  0  |  4  |  4  |
                               |  1  |  2  |  5  |
                               |  1  |  3  |  7  |
```
   - Instead of storing $4 \times 5 = 20$ integers (or $100 \times 100 = 10,000$ at scale), the 3-tuple table stores only $(4 + 1) \times 3 = 15$ integers.

</div>

> **🗓️ Asked In Papers:** [Dec 2024 (Q2(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2024.pdf ':ignore'), [Jun 2026 (Q3(a))](/bca_new/mcs208/pqp/MCS-208_June_2026.pdf ':ignore')

---

### Q037: Write an algorithm to reverse a string :id=q037

🟡 **Medium Priority** • **1x (10 marks)** • *Coding / Long Answer*

**📝 Example PQP Question (Dec 2021 Q1(d)):**

Write an algorithm to reverse a string. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Two-Pointer Algorithm ($O(n)$ time, $O(1)$ auxiliary space):**
```c
void reverseString(char str[]) {
    int len = 0;
    while (str[len] != '\0') len++;
    int i = 0, j = len - 1;
    while (i < j) {
        char tmp = str[i]; str[i] = str[j]; str[j] = tmp;
        i++; j--;
    }
}
```

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q1(d))](/bca_new/mcs208/pqp/MCS-208_Dec_2021.pdf ':ignore')

---

### Q038: Write an algorithm to check whether string S1 is a substring of string S2 :id=q038

🟡 **Medium Priority** • **1x (10 marks)** • *Coding / Long Answer*

**📝 Example PQP Question (Jun 2022 Q1(d)):**

Write an algorithm that accepts two strings, S1 and S2, as input and then find whether S1 is a substring of S2. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Naive Substring Search ($O(n \cdot m)$ worst-case time, $O(1)$ space):**
```c
int isSubstring(char S1[], char S2[]) {
    int m = strlen(S1), n = strlen(S2);
    for (int i = 0; i <= n - m; i++) {
        int j;
        for (j = 0; j < m; j++) {
            if (S2[i + j] != S1[j]) break;
        }
        if (j == m) return i; // Match found at index i
    }
    return -1;
}
```

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q1(d))](/bca_new/mcs208/pqp/MCS-208_June_2022.pdf ':ignore')
