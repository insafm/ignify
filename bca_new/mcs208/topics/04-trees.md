# 04. Trees

> **Syllabus Unit:** Block 2 Unit 6 | **Rank:** #4 | **Frequency Score:** 140 marks | **Coverage:** 10/10 (100%) | **Importance:** Very High
> **Coverage:** 10 canonical questions (`Q023–Q032`) from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q023: Define Tree and Binary Tree and differentiate between them with traversal or conversion variants :id=q023

🔴 **Very High Priority** • **3x (30 marks)** • *Theory / Comparison / Long Answer*

**💡 Concept in Simple Words:**
A General Tree lets any parent have as many children as it wants, while a Binary Tree strictly caps each node at 2 ordered children (`left` and `right`). You can convert any General Tree into a Binary Tree using the **Left-Child / Right-Sibling** rule.

**📝 Example PQP Question (Dec 2023 Q3(b)):**

What are the differences between a tree and a binary tree? Explain the process of converting a tree into a binary tree. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Comparison Table:**

| Feature | General Tree | Binary Tree |
| :--- | :--- | :--- |
| **Node Degree** | Any number ($\ge 0$) of children | At most 2 children (`left` and `right`) |
| **Empty Tree** | Cannot be empty under strict rooted definition | Can be empty (`NULL`) |
| **Child Ordering** | Unordered child set | Left and right children are distinct and ordered |

2. **Conversion Variant (Left-Child / Right-Sibling Rule):**
   - Keep each node's **leftmost child** as its `left` link.
   - Connect siblings horizontally from left to right as `right` links.
   - Remove all remaining parent-to-child links.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q2(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2021.pdf ':ignore'), [Dec 2022 (Q3(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2022.pdf ':ignore'), [Dec 2023 (Q3(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2023.pdf ':ignore')

---

### Q024: Define Binary Tree and write an algorithm for Inorder traversal of a Binary Tree :id=q024

🟠 **High Priority** • **2x (20 marks)** • *Theory / Coding / Long Answer*

**💡 Concept in Simple Words:**
Inorder traversal follows **Left $\rightarrow$ Root $\rightarrow$ Right**. On a Binary Search Tree, this automatically prints all keys in sorted ascending order.

**📝 Example PQP Question (Jun 2026 Q1(d)):**

What is Binary Tree? Write algorithm for Inorder traversal of Binary Tree. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Binary Tree:** Finite set of nodes that is either empty (`NULL`) or consists of a root and two disjoint left and right binary subtrees.
2. **C-Style Inorder Algorithm ($O(n)$ time, $O(h)$ stack space):**
```c
void inorder(struct NODE *curr) {
    if (curr != NULL) {
        inorder(curr->left);
        printf("%d ", curr->value);
        inorder(curr->right);
    }
}
```

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q5(b))](/bca_new/mcs208/pqp/MCS-208_June_2022.pdf ':ignore'), [Jun 2026 (Q1(d))](/bca_new/mcs208/pqp/MCS-208_June_2026.pdf ':ignore')

---

### Q025: Define Binary Tree, its properties, and write an algorithm or code to create or implement it :id=q025

🟠 **High Priority** • **2x (20 marks)** • *Theory / Coding / Long Answer*

**💡 Concept in Simple Words:**
A binary tree of height $h$ can hold at most $2^h - 1$ nodes, and each node in C is a `struct` with `data`, a `left` pointer, and a `right` pointer.

**📝 Example PQP Question (Dec 2025 Q2(a)):**

What is a binary tree? What are its properties? Explain how to create a binary tree with the help of a suitable code. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Properties:**
   - A tree with $n$ nodes has $n - 1$ edges.
   - Level $l$ has at most $2^{l-1}$ nodes (1-indexed root).
   - Height $h$ has at most $2^h - 1$ nodes; minimum height for $n$ nodes is $\lceil \log_2(n+1) \rceil$.
2. **Linked Node & Creation Code:**
```c
struct NODE {
    struct NODE *left;
    int value;
    struct NODE *right;
};

struct NODE* createTree() {
    int x;
    scanf("%d", &x);
    if (x == -1) return NULL;
    struct NODE *p = (struct NODE *)malloc(sizeof(struct NODE));
    p->value = x;
    p->left = createTree();
    p->right = createTree();
    return p;
}
```

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q3(b))](/bca_new/mcs208/pqp/MCS-208_June_2023.pdf ':ignore'), [Dec 2025 (Q2(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2025.pdf ':ignore')

---

### Q026: Explain any two types of traversals of Binary Trees :id=q026

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Coding / Long Answer*

**💡 Concept in Simple Words:**
Tree traversal means visiting every node in a fixed order: **Inorder** visits Left $\rightarrow$ Root $\rightarrow$ Right (sorted order on a BST), while **Preorder** visits Root $\rightarrow$ Left $\rightarrow$ Right (useful for copying a tree).

**📝 Example PQP Question (Dec 2021 Q5(b)):**

Explain any two types of traversals of binary trees. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Preorder Traversal (`Root -> Left -> Right`):**
   - Visit the root node, recursively traverse the left subtree, then recursively traverse the right subtree.
```c
void preorder(struct NODE *curr) {
    if (curr != NULL) {
        printf("%d ", curr->value);
        preorder(curr->left);
        preorder(curr->right);
    }
}
```
2. **Inorder Traversal (`Left -> Root -> Right`):**
   - Recursively traverse the left subtree, visit the root node, then recursively traverse the right subtree.
```c
void inorder(struct NODE *curr) {
    if (curr != NULL) {
        inorder(curr->left);
        printf("%d ", curr->value);
        inorder(curr->right);
    }
}
```
3. **Example Trace:** For a tree with root `10`, left child `5` (children `2, 7`), right child `15`:
   - **Preorder:** `10 -> 5 -> 2 -> 7 -> 15`
   - **Inorder:** `2 -> 5 -> 7 -> 10 -> 15`
4. **Complexity:** Both run in $O(n)$ time and $O(h)$ recursion stack space.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q5(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2021.pdf ':ignore')

---

### Q027: Explain the process of converting a general Tree to a Binary Tree with an example :id=q027

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Diagram / Long Answer*

**💡 Concept in Simple Words:**
Use the **Left-Child / Right-Sibling** rule: each node's `left` pointer points to its *first* child, and its `right` pointer points to its *next sibling* on the same level.

**📝 Example PQP Question (Jun 2022 Q2(b)):**

Explain the process of converting a Tree to a Binary Tree with an example. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Conversion Rules (Left-Child / Right-Sibling):**
   - **Step 1:** Keep the general tree's root as the binary tree's root.
   - **Step 2:** For every node, keep only its **leftmost child** as its `left` pointer and delete all other parent-to-child links.
   - **Step 3:** Connect all siblings of each node horizontally from left to right using `right` pointers (`sibling1->right = sibling2`).
2. **Example:**
```text
General Tree:              Converted Binary Tree:
       A                            A
    /  |  \                        /
   B   C   D                      B
  / \                            / \
 E   F                          E   C
                                 \   \
                                  F   D
```
   - `A`'s leftmost child `B` becomes `A->left`; siblings `C` and `D` become `B->right = C` and `C->right = D`.
   - `B`'s leftmost child `E` becomes `B->left`; sibling `F` becomes `E->right = F`.

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q2(b))](/bca_new/mcs208/pqp/MCS-208_June_2022.pdf ':ignore')

---

### Q028: Define Binary Tree and write an algorithm for Postorder traversal of a Binary Tree :id=q028

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Coding / Long Answer*

**📝 Example PQP Question (Dec 2023 Q1(b)):**

What is a Binary Tree? Write an algorithm to traverse a Binary tree in post-order. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Postorder (`Left -> Right -> Root`):** Visits descendants before the parent; used in directory size calculation and postfix expression evaluation.
2. **C-Style Algorithm:**
```c
void postorder(struct NODE *curr) {
    if (curr != NULL) {
        postorder(curr->left);
        postorder(curr->right);
        printf("%d ", curr->value);
    }
}
```

</div>

> **🗓️ Asked In Papers:** [Dec 2023 (Q1(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2023.pdf ':ignore')

---

### Q029: Define Full Tree and Complete Tree and explain implementation of a Tree using Linked List :id=q029

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Coding / Long Answer*

**📝 Example PQP Question (Jun 2024 Q3(b)):**

What is a full tree ? What is a complete tree? Explain the implementation of a tree using linked list. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Full Tree:** A tree with all leaves at the same level and all non-leaf nodes having identical degree $d$ (a Full Binary Tree of height $h$ has $2^h - 1$ nodes).
2. **Complete Tree:** A $k$-ary positional tree in which all levels are filled from left to right.
3. **Linked Implementation:** Each $k$-ary node contains `data` and $k$ child pointers (`link1..linkk`), or uses a `firstChild` and `nextSibling` linked list.

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q3(b))](/bca_new/mcs208/pqp/MCS-208_June_2024.pdf ':ignore')

---

### Q030: Write non-recursive algorithm for Preorder traversal of a Binary Tree with example :id=q030

🟡 **Medium Priority** • **1x (10 marks)** • *Coding / Long Answer*

**📝 Example PQP Question (Dec 2024 Q1(d)):**

Write non-recursive algorithm for preorder traversal of a Binary tree. Also, explain the algorithm with the help of an example. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Iterative Stack Algorithm (`Root -> Left -> Right`):**
```c
void preorderIterative(struct NODE *root) {
    if (root == NULL) return;
    push(root);
    while (!isEmpty()) {
        struct NODE *v = pop();
        printf("%d ", v->value);
        if (v->right != NULL) push(v->right); // push right first
        if (v->left != NULL)  push(v->left);  // left pops first
    }
}
```
2. **Complexity:** $O(n)$ time; worst-case stack size is $O(n)$.

</div>

> **🗓️ Asked In Papers:** [Dec 2024 (Q1(d))](/bca_new/mcs208/pqp/MCS-208_Dec_2024.pdf ':ignore')

---

### Q031: Write non-recursive algorithm for Postorder traversal of a Binary Tree with example :id=q031

🟡 **Medium Priority** • **1x (10 marks)** • *Coding / Long Answer*

**💡 Concept in Simple Words:**
Postorder (`Left -> Right -> Root`) is the exact reverse of a modified Preorder (`Root -> Right -> Left`). Push `Root -> Right -> Left` into a second stack `S2`, then pop `S2` from top to bottom to get `Left -> Right -> Root`!

**📝 Example PQP Question (Jun 2025 Q1(c)):**

Write non-recursive algorithm for postorder traversal of a binary tree. Explain with the help of an example. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **C-Style Two-Stack Algorithm:**
```c
void postorderIterative(struct NODE *root) {
    if (root == NULL) return;
    pushS1(root);
    while (!isEmptyS1()) {
        struct NODE *curr = popS1();
        pushS2(curr);
        if (curr->left != NULL)  pushS1(curr->left);
        if (curr->right != NULL) pushS1(curr->right);
    }
    while (!isEmptyS2()) {
        printf("%d ", popS2()->value);
    }
}
```
2. **Example Trace:** For tree root `1`, left `2`, right `3`:
   - Push `1` to `S1`. Pop `1` $\rightarrow$ `S2 = [1]`, push `2, 3` to `S1`.
   - Pop `3` $\rightarrow$ `S2 = [1, 3]`. Pop `2` $\rightarrow$ `S2 = [1, 3, 2]`.
   - Pop `S2` from top: `2 -> 3 -> 1` (`Left -> Right -> Root`).
3. **Complexity:** $O(n)$ time and $O(n)$ stack space.

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q1(c))](/bca_new/mcs208/pqp/MCS-208_June_2025.pdf ':ignore')

---

### Q032: Write Preorder and Postorder traversals of the given Expression or Binary Tree :id=q032

🟡 **Medium Priority** • **1x (10 marks)** • *Diagram / Numerical / Long Answer*

**📝 Example PQP Question (Dec 2025 Q1(c)):**

Write preorder and postorder traversals of the following tree: (10 marks)

```text
        *
       / \
      +   /
     / \ / \
    -  5 8  2
   / \
  3   2
```

<div class="q-example-answer">

**✅ Answer:**

1. **Traversal Rules:**
   - **Preorder (`Root -> Left -> Right`):** Produces the **Prefix** expression.
   - **Postorder (`Left -> Right -> Root`):** Produces the **Postfix** expression.
2. **Traversals for the Given Expression Tree:**
   - **Preorder:** `* + - 3 2 5 / 8 2`
   - **Postorder:** `3 2 - 5 + 8 2 / *`

</div>

> **🗓️ Asked In Papers:** [Dec 2025 (Q1(c))](/bca_new/mcs208/pqp/MCS-208_Dec_2025.pdf ':ignore')
