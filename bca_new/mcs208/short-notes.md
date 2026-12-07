# 📝 Short Notes & 5-Mark Primitives (MCS-208: Data Structures and Algorithms)

> **Exam Focus:** With the **Era-2 transition (Dec 2025 – Jun 2026)** introducing `5-mark` fragmented questions (`10 × 5m` in Jun 2026), mastering crisp **definitions, properties, single-primitive algorithms, and representations** is essential. Each item below pairs a **Concept in Simple Words** intuition with an **exam-ready 5-mark answer**.

---

## 📊 Quick Priority Index

| Rank | Q-ID | Question / Topic | Type | Frequency | Priority |
| :---: | :---: | :--- | :---: | :---: | :---: |
| **1** | [**Q013**](/bca_new/mcs208/short-notes?id=q013) | Binary Search Algorithm | Coding / Theory | **3x** (25m) | 🔴 Very High |
| **2** | [**Q005**](/bca_new/mcs208/short-notes?id=q005) | Depth First Search (DFS) Algorithm | Coding / Theory | **2x** (15m) | 🟠 High |
| **3** | [**Q062**](/bca_new/mcs208/short-notes?id=q062) | AVL Tree Insertion Algorithm | Coding / Theory | **2x** (10m) | 🟠 High |
| **4** | [**Q009**](/bca_new/mcs208/short-notes?id=q009) | Graph & Adjacency Matrix Representation | Diagram / Theory | **1x** (5m) | 🟡 Medium |
| **5** | [**Q010**](/bca_new/mcs208/short-notes?id=q010) | Graph & Adjacency List Representation | Diagram / Theory | **1x** (5m) | 🟡 Medium |
| **6** | [**Q022**](/bca_new/mcs208/short-notes?id=q022) | Stack `isEmpty` Algorithm | Coding / Theory | **1x** (5m) | 🟡 Medium |
| **7** | [**Q052**](/bca_new/mcs208/short-notes?id=q052) | Circular Queue Deletion Algorithm | Coding / Theory | **1x** (5m) | 🟡 Medium |
| **8** | [**Q060**](/bca_new/mcs208/short-notes?id=q060) | Doubly Linked List Deletion Algorithm | Coding / Theory | **1x** (5m) | 🟡 Medium |
| **9** | [**Q066**](/bca_new/mcs208/short-notes?id=q066) | B-Tree Definition & Applications | Theory | **1x** (5m) | 🟡 Medium |
| **10** | [**Q067**](/bca_new/mcs208/short-notes?id=q067) | Red-Black Tree Definition & Properties | Theory | **1x** (5m) | 🟡 Medium |
| **11** | [**Q068**](/bca_new/mcs208/short-notes?id=q068) | AVL Tree Deletion Algorithm | Coding / Theory | **1x** (5m) | 🟡 Medium |
| **12** | [**Q073**](/bca_new/mcs208/short-notes?id=q073) | Sequential File Organization & Advantages | Theory | **1x** (5m) | 🟡 Medium |
| **13** | [**Q063**](/bca_new/mcs208/short-notes?id=q063) | Binary Search Trees (Short Note) | Theory | **1x** (10m) | 🟡 Medium |
| **14** | [**Q074**](/bca_new/mcs208/short-notes?id=q074) | Tries Definition & Characteristics | Theory | **1x** (10m) | ⚪ Low |

---

## 🔴 High-Frequency 5-Mark Primitives & Short Notes

### Q013: Binary Search Algorithm :id=q013

🔴 **Very High Priority** • **3x (25 marks)** • *Dec 2021 Q3(b), Dec 2022 Q1(c), Dec 2025 Q5(b)*

**💡 Concept in Simple Words:**
Like looking up a word in a dictionary by opening straight to the middle—if your target comes earlier, you throw away the entire second half; if later, you throw away the first half.

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Precondition:** Input array `A[0..n-1]` must be **sorted**.
* **C-Style Algorithm:**
```c
int binarySearch(int A[], int n, int key) {
    int low = 0, high = n - 1, mid;
    while (low <= high) {
        mid = (low + high) / 2;
        if (A[mid] == key) return mid;
        else if (key < A[mid]) high = mid - 1;
        else low = mid + 1;
    }
    return -1;
}
```
* **Complexity:** Best Case = $O(1)$; Average & Worst Case = $O(\log_2 n)$.

</details>

---

### Q005: Depth First Search (DFS) Algorithm :id=q005

🟠 **High Priority** • **2x (15 marks)** • *Dec 2021 Q4(b), Jun 2026 Q2(a)*

**💡 Concept in Simple Words:**
Walking a maze by always taking the first unexplored corridor until you hit a dead end, then backtracking to the last junction with an untried path.

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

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
* **Complexity:** $O(V^2)$ for Adjacency Matrix; $O(V + E)$ for Adjacency List.

</details>

---

### Q062: AVL Tree Insertion Algorithm :id=q062

🟠 **High Priority** • **2x (10 marks)** • *Dec 2025 Q5(a), Jun 2026 Q4(a)(i)*

**💡 Concept in Simple Words:**
Insert the new key just like a normal BST, then walk back up to the root checking each ancestor's balance factor (`height(L) - height(R)`). If any node tilts by $\pm 2$, snap it back with an LL, RR, LR, or RL rotation.

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

1. Perform standard recursive BST insertion (`key < node->key` go left; `key > node->key` go right).
2. Backtrack up the insertion path, updating `height = 1 + max(h(left), h(right))` and computing `bf = h(left) - h(right)`.
3. If `|bf| > 1`, restore balance with the matching rotation:
   - **LL:** `bf > 1 && key < node->left->key` $\rightarrow$ Right Rotate(`node`)
   - **RR:** `bf < -1 && key > node->right->key` $\rightarrow$ Left Rotate(`node`)
   - **LR:** `bf > 1 && key > node->left->key` $\rightarrow$ Left Rotate(`node->left`), then Right Rotate(`node`)
   - **RL:** `bf < -1 && key < node->right->key` $\rightarrow$ Right Rotate(`node->right`), then Left Rotate(`node`)

</details>

---

### Q009: Graph & Adjacency Matrix Representation :id=q009

🟡 **Medium Priority** • **1x (5 marks)** • *Dec 2025 Q4(b)*

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Graph:** $G = (V, E)$ consisting of a finite set of vertices $V$ and edges $E \subseteq V \times V$.
* **Adjacency Matrix:** An $n \times n$ matrix $A$ where $A[i][j] = 1$ (or edge weight $w$) if $(i, j) \in E$, and $0$ otherwise. For undirected graphs, $A$ is symmetric ($A = A^T$). Space complexity is $O(V^2)$.

</details>

---

### Q010: Graph & Adjacency List Representation :id=q010

🟡 **Medium Priority** • **1x (5 marks)** • *Jun 2026 Q3(b)*

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Adjacency List:** An array `adj[]` of $|V|$ linked lists where `adj[u]` stores all vertices $v$ adjacent to $u$ ($(u, v) \in E$).
* **Space:** $O(V + E)$ for directed graphs and $O(V + 2E)$ for undirected graphs—far more memory-efficient than $O(V^2)$ matrices for sparse graphs.

</details>

---

### Q022: Stack `isEmpty` Algorithm :id=q022

🟡 **Medium Priority** • **1x (5 marks)** • *Jun 2026 Q1(b)*

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Stack:** Linear LIFO (Last-In-First-Out) data structure where insertions (`push`) and deletions (`pop`) occur only at `top`.
```c
int isEmpty(int top) {
    if (top == -1) // use top == 0 if 1-indexed as in IGNOU Block-2
        return 1;  // Stack is empty
    else
        return 0;  // Stack is not empty
}
```

</details>

---

### Q052: Circular Queue Deletion Algorithm :id=q052

🟡 **Medium Priority** • **1x (5 marks)** • *Jun 2026 Q2(b)*

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

```c
int deleteCircularQueue(int cq[], int *front, int *rear, int MAX) {
    if (*front == -1) {
        printf("Queue Underflow\n");
        return -1;
    }
    int item = cq[*front];
    if (*front == *rear) { // last element removed
        *front = -1;
        *rear = -1;
    } else {
        *front = (*front + 1) % MAX;
    }
    return item;
}
```

</details>

---

### Q060: Doubly Linked List Deletion Algorithm :id=q060

🟡 **Medium Priority** • **1x (5 marks)** • *Jun 2026 Q5(b)*

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

1. If `head == NULL`, print `"Underflow"` and return; otherwise locate target node `curr`.
2. If `curr == head`: `head = curr->right; if (head != NULL) head->left = NULL;`.
3. Else: `curr->left->right = curr->right; if (curr->right != NULL) curr->right->left = curr->left;`.
4. Call `free(curr);`.

</details>

---

### Q066: B-Tree Definition & Applications :id=q066

🟡 **Medium Priority** • **1x (5 marks)** • *Dec 2025 Q4(c)*

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Definition:** A balanced $m$-way search tree that keeps height low by storing multiple keys per node, minimizing secondary-storage (disk) block reads.
* **Applications:** Database table indexing (reducing $O(n)$ scans to $O(\log n)$ disk seeks), RDBMS storage engines, and file-system directory indexing.

</details>

---

### Q067: Red-Black Tree Definition & Properties :id=q067

🟡 **Medium Priority** • **1x (5 marks)** • *Jun 2026 Q1(c)*

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Definition:** A self-balancing BST storing one extra color bit (`Red` or `Black`) per node to guarantee $O(\log n)$ worst-case search, insertion, and deletion.
* **Four Core Properties:**
  1. Every node is colored either **Red** or **Black**.
  2. The **root** node is always **Black**.
  3. If a node is **Red**, both of its children must be **Black** (no two adjacent Red nodes).
  4. Every simple path from a node to its descendant `NULL` leaves contains the exact same number of **Black** nodes (`black height`).

</details>

---

### Q068: AVL Tree Deletion Algorithm :id=q068

🟡 **Medium Priority** • **1x (5 marks)** • *Jun 2026 Q4(a)(ii)*

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

1. Delete the node using standard BST deletion (0 children: remove; 1 child: promote child; 2 children: replace with inorder successor/predecessor and delete that node).
2. Walk back up toward the root, updating node heights along the ancestor path.
3. At every ancestor where `|bf| == 2`, apply LL, LR, RR, or RL rotations based on the taller child's balance factor (`>= 0` vs. `< 0`).

</details>

---

### Q073: Sequential File Organization & Advantages :id=q073

🟡 **Medium Priority** • **1x (5 marks)** • *Jun 2026 Q3(c)*

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Definition:** A file structure storing and accessing records strictly in sequence (either as arrival-ordered **Pile Files** or key-ordered **Sorted Files**).
* **Advantages:** Simple implementation, maximum storage efficiency (zero index overhead), ideal for batch processing and archival, and compatible with low-cost magnetic tape media.

</details>

---

### Q063: Binary Search Trees (Short Note) :id=q063

🟡 **Medium Priority** • **1x (10 marks)** • *Jun 2023 Q5(b)*

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **BST Invariant:** For every node, all keys in the left subtree are strictly smaller (`left < root`) and all keys in the right subtree are strictly larger (`root < right`).
* **Properties & Complexity:** Inorder traversal outputs keys in sorted ascending order; search, insertion, and deletion take $O(h)$ time ($O(\log n)$ when balanced, $O(n)$ when skewed).

</details>

---

### Q074: Tries Definition & Main Characteristics :id=q074

⚪ **Low Priority** • **1x (10 marks)** • *Jun 2024 Q4(a)*

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Definition:** A tree-based prefix retrieval structure (`reTRIEval`) used for fast lookup of string keys (or bit keys in binary tries).
* **Characteristics:** (1) Child nodes of any node share a common prefix; (2) Edges represent individual characters/bits and node position encodes the key; (3) String lookup uses DFS along character edges in $O(n)$ time for key length $n$.

</details>
