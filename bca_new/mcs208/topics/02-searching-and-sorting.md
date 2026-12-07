# 02. Searching and Sorting

> **Syllabus Unit:** Block 3 Unit 9 | **Rank:** #2 | **Frequency Score:** 155 marks | **Coverage:** 10/10 (100%) | **Importance:** Very High
> **Coverage:** 6 canonical questions (`Q011–Q016`) from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q011: Write Bubble Sort algorithm, trace sorting on given dataset, and explain time complexities :id=q011

🔴 **Very High Priority** • **5x (50 marks)** • *Coding / Numerical / Long Answer*

**💡 Concept in Simple Words:**
Bubble Sort repeatedly walks through the list comparing neighboring pairs and swapping them if they're in the wrong order—just like air bubbles rising to the top, the largest number floats to the end on every pass.

**📝 Example PQP Question (Dec 2024 Q4(b)):**

Write an algorithm for Bubble sort. Sort the following set of data in ascending order using bubble sort. Show all steps of application of algorithm: `10, 5, 6, 7, 15, 8`. Also, explain Best case, Average case and Worst case time complexities of bubble sort. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **C-Style Algorithm:**
```c
void bubbleSort(int a[], int n) {
    for (int i = 0; i < n - 1; i++) {
        int swapped = 0;
        for (int j = 0; j < n - 1 - i; j++) {
            if (a[j] > a[j + 1]) {
                int tmp = a[j]; a[j] = a[j + 1]; a[j + 1] = tmp;
                swapped = 1;
            }
        }
        if (!swapped) break; // Early exit for already-sorted input
    }
}
```
2. **Time & Space Complexities:**
   - **Best Case:** $O(n)$ (already sorted with early-exit `swapped` flag; $n - 1$ comparisons).
   - **Average Case:** $O(n^2)$.
   - **Worst Case:** $O(n^2)$ (reverse sorted; $n(n-1)/2$ comparisons and swaps).
   - **Space Complexity:** $O(1)$ (in-place).
3. **Verified Pass-by-Pass Traces:**
   - **Dec 2021 (`100, 50, 60, 70, 150, 80`):** Pass 1 `[50, 60, 70, 100, 80, 150]`; Pass 2 `[50, 60, 70, 80, 100, 150]`; Pass 3 (no swaps, stop).
   - **Dec 2024 (`10, 5, 6, 7, 15, 8`):** Pass 1 `[5, 6, 7, 10, 8, 15]`; Pass 2 `[5, 6, 7, 8, 10, 15]`.
   - **Dec 2025 (`25, 8, 22, 90, 80, 60, 10`):** Pass 1 `[8, 22, 25, 80, 60, 10, 90]`; Pass 2 `[8, 22, 25, 60, 10, 80, 90]`; Pass 3 `[8, 22, 25, 10, 60, 80, 90]`; Pass 4 `[8, 22, 10, 25, 60, 80, 90]`; Pass 5 `[8, 10, 22, 25, 60, 80, 90]`.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q1(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2021.pdf ':ignore'), [Jun 2023 (Q5(a))](/bca_new/mcs208/pqp/MCS-208_June_2023.pdf ':ignore'), [Dec 2023 (Q5(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2023.pdf ':ignore'), [Dec 2024 (Q4(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2024.pdf ':ignore'), [Dec 2025 (Q4(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2025.pdf ':ignore')

---

### Q012: Write Quick Sort algorithm, sort given data with all steps, and state best and worst case complexities :id=q012

🔴 **Very High Priority** • **3x (30 marks)** • *Coding / Numerical / Long Answer*

**💡 Concept in Simple Words:**
Pick a "pivot" element, put everything smaller to its left and everything larger to its right, then recursively sort the left and right halves.

**📝 Example PQP Question (Jun 2025 Q5(b)):**

Write an algorithm for quick sort. Sort the following set of data in ascending order using quick sort. Show all steps of application of the algorithm: `10, 5, 6, 7, 15, 8`. Write the best case and worst case time complexities. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **C-Style Algorithm (C.A.R. Hoare Divide-and-Conquer):**
```c
int partition(int A[], int low, int high) {
    int pivot = A[low], i = low + 1, j = high;
    while (i <= j) {
        while (i <= high && A[i] <= pivot) i++;
        while (A[j] > pivot) j--;
        if (i < j) { int t = A[i]; A[i] = A[j]; A[j] = t; }
    }
    int t = A[low]; A[low] = A[j]; A[j] = t;
    return j;
}

void quickSort(int A[], int low, int high) {
    if (low < high) {
        int p = partition(A, low, high);
        quickSort(A, low, p - 1);
        quickSort(A, p + 1, high);
    }
}
```
2. **Verified Partition Trace (`10, 5, 6, 7, 15, 8`, first-element pivot):**
   - Partition `[0..5]`, `pivot = 10` placed at index 4: `[8, 5, 6, 7, 10, 15]`
   - Partition `[0..3]`, `pivot = 8` placed at index 3: `[7, 5, 6, 8, 10, 15]`
   - Partition `[0..2]`, `pivot = 7` placed at index 2: `[6, 5, 7, 8, 10, 15]`
   - Partition `[0..1]`, `pivot = 6` placed at index 1: `[5, 6, 7, 8, 10, 15]`
   *(For Jun 2022 dataset `110, 50, 60, 70, 150, 80`, identical pivot swaps produce `[50, 60, 70, 80, 110, 150]`.)*
3. **Time Complexities:** Best / Average Case = $O(n \log n)$; Worst Case = $O(n^2)$ (already sorted or reverse sorted with extreme pivot).

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q1(b))](/bca_new/mcs208/pqp/MCS-208_June_2022.pdf ':ignore'), [Jun 2024 (Q1(c))](/bca_new/mcs208/pqp/MCS-208_June_2024.pdf ':ignore'), [Jun 2025 (Q5(b))](/bca_new/mcs208/pqp/MCS-208_June_2025.pdf ':ignore')

---

### Q013: Define Binary Search and write or explain its algorithm with an example :id=q013

🔴 **Very High Priority** • **3x (25 marks)** • *Theory / Coding / Short & Long Answer*

**💡 Concept in Simple Words:**
Open a sorted list right at the middle: if the target is smaller, discard the entire right half; if larger, discard the left half—halving the search space every step.

**📝 Example PQP Question (Dec 2025 Q5(b)):**

Write binary search algorithm. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Prerequisite:** Input array `A[0..n-1]` must be **sorted**.
2. **C-Style Algorithm:**
```c
int binarySearch(int A[], int n, int key) {
    int low = 0, high = n - 1;
    while (low <= high) {
        int mid = (low + high) / 2;
        if (A[mid] == key) return mid;
        else if (key < A[mid]) high = mid - 1;
        else low = mid + 1;
    }
    return -1;
}
```
3. **Example:** Searching `30` in `[10, 20, 30, 40, 50]`: `low=0, high=4 -> mid=2` (`A[2] == 30`), found in 1 comparison.
4. **Complexity:** Best Case = $O(1)$; Average & Worst Case = $O(\log_2 n)$.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q3(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2021.pdf ':ignore'), [Dec 2022 (Q1(c))](/bca_new/mcs208/pqp/MCS-208_Dec_2022.pdf ':ignore'), [Dec 2025 (Q5(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2025.pdf ':ignore')

---

### Q014: Define Linear Search and write an algorithm for it :id=q014

🟠 **High Priority** • **2x (20 marks)** • *Theory / Coding / Long Answer*

**💡 Concept in Simple Words:**
Check each element one by one from start to end until you find the key or reach the end of the array. Works even on unsorted lists.

**📝 Example PQP Question (Dec 2023 Q1(c)):**

What is Linear Search ? Write an algorithm for it. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definition:** Sequential scan comparing `key` against `A[0]` through `A[n-1]` one by one until a match is found or the array ends. Works on unsorted arrays.
2. **C-Style Algorithm:**
```c
int linearSearch(int A[], int n, int key) {
    for (int i = 0; i < n; i++) {
        if (A[i] == key) return i;
    }
    return -1;
}
```
3. **Complexity:** Best Case = $O(1)$ (first position); Average Case = $(n+1)/2 \rightarrow O(n)$; Worst Case = $O(n)$.

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q1(c))](/bca_new/mcs208/pqp/MCS-208_June_2023.pdf ':ignore'), [Dec 2023 (Q1(c))](/bca_new/mcs208/pqp/MCS-208_Dec_2023.pdf ':ignore')

---

### Q015: Write Insertion Sort algorithm and sort given list showing intermediate steps :id=q015

🟠 **High Priority** • **2x (20 marks)** • *Coding / Numerical / Long Answer*

**💡 Concept in Simple Words:**
Like sorting playing cards in your hand—pick up the next card and slide it left past any larger cards until it sits in its proper sorted spot.

**📝 Example PQP Question (Jun 2026 Q4(b)):**

Write algorithm for Insertion Sort. Sort the following list, using Insertion Sort, showing intermediate steps: `8 20 15 28 9` (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **C-Style Algorithm:**
```c
void insertionSort(int A[], int n) {
    for (int i = 1; i < n; i++) {
        int key = A[i], j = i - 1;
        while (j >= 0 && A[j] > key) {
            A[j + 1] = A[j];
            j--;
        }
        A[j + 1] = key;
    }
}
```
2. **Verified Trace on `8, 20, 15, 28, 9`:**
   - **Step 1 (insert `20`):** `[8, 20, 15, 28, 9]`
   - **Step 2 (insert `15`):** `[8, 15, 20, 28, 9]`
   - **Step 3 (insert `28`):** `[8, 15, 20, 28, 9]`
   - **Step 4 (insert `9`):** `[8, 9, 15, 20, 28]`
3. **Complexity:** Best Case = $O(n)$ (already sorted); Average & Worst Case = $O(n^2)$ (reverse sorted).

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q5(a))](/bca_new/mcs208/pqp/MCS-208_June_2024.pdf ':ignore'), [Jun 2026 (Q4(b))](/bca_new/mcs208/pqp/MCS-208_June_2026.pdf ':ignore')

---

### Q016: Define Linear Search and explain how it differs from Binary Search :id=q016

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Comparison / Long Answer*

**💡 Concept in Simple Words:**
Linear Search checks every item sequentially (works on any list, $O(n)$), while Binary Search jumps to the middle and halves the list each step (requires sorted data, $O(\log n)$).

**📝 Example PQP Question (Jun 2022 Q3(b)):**

What is Linear Search ? How does it differ from Binary Search ? (10 marks)

<div class="q-example-answer">

**✅ Answer:**

| Parameter | Linear Search | Binary Search |
| :--- | :--- | :--- |
| **Precondition** | Works on unsorted or sorted arrays | Requires strictly sorted array |
| **Mechanism** | Sequential element-by-element scan | Divide-and-conquer midpoint halving |
| **Worst-Case Time** | $O(n)$ ($n$ comparisons) | $O(\log_2 n)$ ($\approx \log_2 n$ comparisons) |
| **Best Use Case** | Small lists or single unsorted search | Large, frequently queried static datasets |

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q3(b))](/bca_new/mcs208/pqp/MCS-208_June_2022.pdf ':ignore')
