# 09. Advanced Trees

> **Syllabus Unit:** Block 3 Unit 7 | **Rank:** #9 | **Frequency Score:** 85 marks | **Coverage:** 7/10 (70%) | **Importance:** High
> **Coverage:** 8 canonical questions (`Q061–Q068`) from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q061: Define AVL Tree, its properties, and explain rotations used to balance an unbalanced AVL tree :id=q061

🔴 **Very High Priority** • **3x (30 marks)** • *Theory / Diagram / Long Answer*

**💡 Concept in Simple Words:**
A normal BST can degrade into a skewed linked list ($O(n)$ search). An AVL Tree keeps itself balanced by forcing every node's left and right subtree heights to differ by at most `1`—using LL, RR, LR, or RL rotations whenever an update breaks that rule.

**📝 Example PQP Question (Jun 2025 Q4(b)):**

What are the characteristics of an AVL tree? How do rotations help in balancing an AVL tree when it becomes unbalanced ? (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Properties:** Height-balanced BST where every node maintains $|\text{height}(\text{Left}) - \text{height}(\text{Right})| \le 1$ (IGNOU Block-3 encodes balance factors as `-1, 0, +1`), guaranteeing $O(\log n)$ worst-case search.
2. **Four Balancing Rotations:**
   - **LL Rotation (Single Right):** Insertion in left subtree of left child; promote left child.
   - **RR Rotation (Single Left):** Insertion in right subtree of right child; promote right child.
   - **LR Rotation (Double: Left then Right):** Insertion in right subtree of left child.
   - **RL Rotation (Double: Right then Left):** Insertion in left subtree of right child.

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q4(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2022.pdf ':ignore'), [Dec 2024 (Q5(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2024.pdf ':ignore'), [Jun 2025 (Q4(b))](/bca_new/mcs208/pqp/MCS-208_June_2025.pdf ':ignore')

---

### Q062: Define AVL Tree and write or explain the algorithm for insertion of a node into an AVL tree :id=q062

🟠 **High Priority** • **2x (10 marks)** • *Theory / Coding / Short Answer*

**💡 Concept in Simple Words:**
Insert the new key just like a normal BST, then walk back up to the root checking each node's balance factor (`height(left) - height(right)`). If any node tilts to `+2` or `-2`, apply the matching rotation (`LL`, `RR`, `LR`, or `RL`) to restore balance.

**📝 Example PQP Question (Jun 2026 Q4(a)(i)):**

What is AVL tree? Write algorithms for: (i) Insertion of a node into an AVL tree (5 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **AVL Tree:** A self-balancing Binary Search Tree where every node maintains a **balance factor** $BF = \text{height}(\text{left}) - \text{height}(\text{right}) \in \{-1, 0, +1\}$.
2. **Insertion Algorithm:**
```c
struct Node* insertAVL(struct Node* node, int key) {
    // 1. Standard BST insertion
    if (node == NULL) return newNode(key);
    if (key < node->key)      node->left  = insertAVL(node->left, key);
    else if (key > node->key) node->right = insertAVL(node->right, key);
    else return node; // Duplicate keys not allowed

    // 2. Update height and compute balance factor
    node->height = 1 + max(height(node->left), height(node->right));
    int bf = height(node->left) - height(node->right);

    // 3. Rebalance using LL, RR, LR, or RL rotation
    if (bf > 1 && key < node->left->key)  return rightRotate(node);       // LL
    if (bf < -1 && key > node->right->key) return leftRotate(node);       // RR
    if (bf > 1 && key > node->left->key) {                                // LR
        node->left = leftRotate(node->left);
        return rightRotate(node);
    }
    if (bf < -1 && key < node->right->key) {                              // RL
        node->right = rightRotate(node->right);
        return leftRotate(node);
    }
    return node;
}
```
3. **Complexity:** $O(\log n)$ time for search, insertion, and rebalancing.

</div>

> **🗓️ Asked In Papers:** [Dec 2025 (Q5(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2025.pdf ':ignore'), [Jun 2026 (Q4(a)(i))](/bca_new/mcs208/pqp/MCS-208_June_2026.pdf ':ignore')

---

### Q063: Write a short note on Binary Search Trees (BST) :id=q063

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Short Note / Long Answer*

**📝 Example PQP Question (Jun 2023 Q5(b)):**

Write a short note on Binary Search Trees. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Invariant:** Every node satisfies `left_keys < node_key < right_keys`, and both subtrees are BSTs.
2. **Properties & Complexity:** Inorder traversal yields keys in ascending order; search/insert/delete take $O(h)$ time ($O(\log n)$ balanced, $O(n)$ skewed).

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q5(b))](/bca_new/mcs208/pqp/MCS-208_June_2023.pdf ':ignore')

---

### Q064: Define Binary Search Tree (BST) and explain how it differs from a Binary Tree :id=q064

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Comparison / Long Answer*

**📝 Example PQP Question (Dec 2023 Q4(a)):**

What is a Binary Search Tree? How does it differ from a Binary Tree? (10 marks)

<div class="q-example-answer">

**✅ Answer:**

| Parameter | Binary Tree | Binary Search Tree (BST) |
| :--- | :--- | :--- |
| **Ordering Rule** | No ordering constraint on keys | `Left < Root < Right` invariant at every node |
| **Search Complexity** | $O(n)$ (full traversal needed) | $O(h)$ ($O(\log n)$ balanced, $O(n)$ skewed) |
| **Inorder Traversal** | Arbitrary sequence | Sorted ascending sequence |
| **Primary Use** | Expression trees, hierarchy | Fast dynamic lookup and sorting |

</div>

> **🗓️ Asked In Papers:** [Dec 2023 (Q4(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2023.pdf ':ignore')

---

### Q065: Define B-Tree and its properties; construct a B-Tree of order 5 for given keys :id=q065

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Numerical / Long Answer*

**📝 Example PQP Question (Dec 2024 Q3(a)):**

What is a B-tree and what are its properties? Create a B-tree of order 5, if the following list of keys are inserted into the empty B-tree in the order: `25, 10, 15, 28, 40, 30, 5, 2, 35, 42, 50` (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **B-Tree Order 5 Rules:** Max children = `5`, max keys per node = `4`; min children (non-root internal) = `3`, min keys (non-root) = `2`; all leaves sit at the same level.
2. **Verified Construction Trace (`25, 10, 15, 28, 40, 30, 5, 2, 35, 42, 50`):**
   - Insert `25, 10, 15, 28`: Root `[10, 15, 25, 28]`.
   - Insert `40` (5 keys overflow $\rightarrow$ promote median `25`): Root `[25]`, leaves `[10, 15]` and `[28, 40]`.
   - Insert `30, 5, 2, 35`: Root `[25]`, leaves `[2, 5, 10, 15]` and `[28, 30, 35, 40]`.
   - Insert `42` (right leaf overflows $\rightarrow$ promote median `35`): Root `[25, 35]`, leaves `[2, 5, 10, 15]`, `[28, 30]`, `[40, 42]`.
   - Insert `50`: Final Root `[25, 35]` with leaves `[2, 5, 10, 15]`, `[28, 30]`, `[40, 42, 50]`.

</div>

> **🗓️ Asked In Papers:** [Dec 2024 (Q3(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2024.pdf ':ignore')

---

### Q066: Define B-Trees and list their applications :id=q066

🟡 **Medium Priority** • **1x (5 marks)** • *Theory / Short Answer*

**📝 Example PQP Question (Dec 2025 Q4(c)):**

What are B-trees? What are its applications? (5 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definition:** Balanced $m$-way search tree designed to keep height low by storing many keys per node, minimizing secondary-storage (disk) reads.
2. **Applications:** Database table indexing (reducing $O(n)$ scan to $O(\log n)$ disk seeks), RDBMS storage engines, and file-system directory indexing.

</div>

> **🗓️ Asked In Papers:** [Dec 2025 (Q4(c))](/bca_new/mcs208/pqp/MCS-208_Dec_2025.pdf ':ignore')

---

### Q067: Define Red-Black Tree and write its properties :id=q067

🟡 **Medium Priority** • **1x (5 marks)** • *Theory / Short Answer*

**📝 Example PQP Question (Jun 2026 Q1(c)):**

What is Red-Black tree ? Write its properties. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definition:** Self-balancing BST storing one extra color bit (`Red` or `Black`) per node to guarantee $O(\log n)$ worst-case search.
2. **Properties:**
   - **Property 1:** Every node is colored either **Red** or **Black**.
   - **Property 2:** The **root** node is always **Black**.
   - **Property 3:** If a node is **Red**, both of its children must be **Black** (no adjacent Red nodes).
   - **Property 4:** Every simple path from a node to its descendant leaves contains the exact same number of **Black** nodes (`black height` $bh(x)$).

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q1(c))](/bca_new/mcs208/pqp/MCS-208_June_2026.pdf ':ignore')

---

### Q068: Write an algorithm for deletion of a node from an AVL tree :id=q068

🟡 **Medium Priority** • **1x (5 marks)** • *Coding / Short Answer*

**💡 Concept in Simple Words:**
Delete the node using standard BST deletion, then walk back up to the root updating heights and fixing any `|bf| == 2` imbalance using LL, LR, RR, or RL rotations.

**📝 Example PQP Question (Jun 2026 Q4(a)(ii)):**

What is AVL tree? Write algorithms for: (ii) Deletion of a node from an AVL-tree (5 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Algorithm Steps:**
   - **Step 1 (Standard BST Deletion):**
     - *0 children (Leaf):* Free the node and return `NULL`.
     - *1 child:* Replace the node with its non-NULL child and free it.
     - *2 children:* Find the **inorder successor** (smallest node in the right subtree), copy its key into the current node, and recursively delete the inorder successor.
   - **Step 2 (Update Height & Balance Factor):** On the return path up to the root, update `height = 1 + max(h(left), h(right))` and compute `bf = h(left) - h(right)`.
   - **Step 3 (Rebalance if `|bf| > 1`):**
     - **LL:** `bf > 1 && getBF(root->left) >= 0` $\rightarrow$ `rightRotate(root)`
     - **LR:** `bf > 1 && getBF(root->left) < 0` $\rightarrow$ `leftRotate(root->left)` then `rightRotate(root)`
     - **RR:** `bf < -1 && getBF(root->right) <= 0` $\rightarrow$ `leftRotate(root)`
     - **RL:** `bf < -1 && getBF(root->right) > 0` $\rightarrow$ `rightRotate(root->right)` then `leftRotate(root)`
2. **Complexity:** $O(\log n)$ time (at most $O(\log n)$ rotations up the ancestor path).

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q4(a)(ii))](/bca_new/mcs208/pqp/MCS-208_June_2026.pdf ':ignore')
