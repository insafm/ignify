# 08. Linked Lists

> **Syllabus Unit:** Block 1 Unit 3 | **Rank:** #8 | **Frequency Score:** 95 marks | **Coverage:** 10/10 (100%) | **Importance:** High
> **Coverage:** 8 canonical questions (`Q053–Q060`) from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q053: Define Doubly Linked List and write an algorithm for its implementation :id=q053

🟠 **High Priority** • **2x (20 marks)** • *Theory / Coding / Long Answer*

**💡 Concept in Simple Words:**
Unlike a Singly Linked List (one-way street), each Doubly Linked List node holds both a `left` (previous) and `right` (next) pointer—letting you traverse forward and backward.

**📝 Example PQP Question (Dec 2023 Q3(a)):**

What are Doubly Linked Lists ? Write an algorithm for implementation of a doubly linked list. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definition:** Linked list whose nodes contain three fields—`left` (previous pointer), `data`, and `right` (next pointer)—allowing bidirectional traversal.
2. **C-Style Implementation:**
```c
struct dl_list {
    int data;
    struct dl_list *left, *right;
};

struct dl_list* createDLL(int val) {
    struct dl_list *newnode = (struct dl_list *)malloc(sizeof(struct dl_list));
    newnode->data = val;
    newnode->left = NULL;
    newnode->right = NULL;
    return newnode;
}
// Linking curr -> newnode:
// curr->right = newnode; newnode->left = curr;
```

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q3(a))](/bca_new/mcs208/pqp/MCS-208_June_2023.pdf ':ignore'), [Dec 2023 (Q3(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2023.pdf ':ignore')

---

### Q054: Define Circular Linked List and write an algorithm for insertion of an element (including at end) :id=q054

🟠 **High Priority** • **2x (20 marks)** • *Theory / Coding / Long Answer*

**💡 Concept in Simple Words:**
In a Circular Linked List, the last node doesn't point to `NULL`—it points back to `head`, forming a closed loop.

**📝 Example PQP Question (Dec 2024 Q2(a)):**

What are circular linked lists ? What is the procedure for inserting a new node at the end of circular linked list ? (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definition:** Linked list in which the last node's `next` pointer points back to the `head` node rather than `NULL`.
2. **Insert at End Algorithm:**
```c
void insertAtEndCLL(struct node **head, int val) {
    struct node *newNode = (struct node *)malloc(sizeof(struct node));
    newNode->data = val;
    if (*head == NULL) {
        *head = newNode;
        newNode->next = *head;
        return;
    }
    struct node *temp = *head;
    while (temp->next != *head) temp = temp->next;
    temp->next = newNode;
    newNode->next = *head;
}
```

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q3(a))](/bca_new/mcs208/pqp/MCS-208_June_2024.pdf ':ignore'), [Dec 2024 (Q2(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2024.pdf ':ignore')

---

### Q055: Write an algorithm to insert an element into a Singly Linked List :id=q055

🟡 **Medium Priority** • **1x (10 marks)** • *Coding / Long Answer*

**💡 Concept in Simple Words:**
Insertion in a linked list never shifts elements—you just allocate a new node and rewire at most two `next` pointers.

**📝 Example PQP Question (Dec 2021 Q2(a)):**

Write an algorithm to insert an element into a singly linked list. Make necessary assumptions. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

```c
struct node { int data; struct node *next; };

// 1. Insert at Beginning ($O(1)$)
void insertAtBeginning(struct node **head, int val) {
    struct node *newNode = (struct node *)malloc(sizeof(struct node));
    newNode->data = val;
    newNode->next = *head;
    *head = newNode;
}

// 2. Insert at End ($O(n)$)
void insertAtEnd(struct node **head, int val) {
    struct node *newNode = (struct node *)malloc(sizeof(struct node));
    newNode->data = val;
    newNode->next = NULL;
    if (*head == NULL) { *head = newNode; return; }
    struct node *temp = *head;
    while (temp->next != NULL) temp = temp->next;
    temp->next = newNode;
}

// 3. Insert After a Given Node Key
void insertAfter(struct node *head, int key, int val) {
    struct node *temp = head;
    while (temp != NULL && temp->data != key) temp = temp->next;
    if (temp == NULL) { printf("Key not found\n"); return; }
    struct node *newNode = (struct node *)malloc(sizeof(struct node));
    newNode->data = val;
    newNode->next = temp->next;
    temp->next = newNode;
}
```

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q2(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2021.pdf ':ignore')

---

### Q056: Write an algorithm to delete an element from a Singly Linked List :id=q056

🟡 **Medium Priority** • **1x (10 marks)** • *Coding / Long Answer*

**📝 Example PQP Question (Jun 2022 Q2(a)):**

Write an algorithm to delete an element from a Singly Linked List. Make necessary assumptions. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

```c
void deleteNode(struct node **head, int key) {
    if (*head == NULL) { printf("List is empty\n"); return; }
    struct node *curr = *head, *prev = NULL;
    if (curr->data == key) {
        *head = curr->next; free(curr); return;
    }
    while (curr != NULL && curr->data != key) {
        prev = curr; curr = curr->next;
    }
    if (curr == NULL) { printf("Key not found\n"); return; }
    prev->next = curr->next;
    free(curr);
}
```

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q2(a))](/bca_new/mcs208/pqp/MCS-208_June_2022.pdf ':ignore')

---

### Q057: Define Singly Linked List and write an algorithm for its implementation :id=q057

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Coding / Long Answer*

**📝 Example PQP Question (Dec 2022 Q3(a)):**

What are Singly Linked Lists ? Write an algorithm for implementation of a Singly Linked List. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definition:** Dynamic chain of nodes where each node holds `data` and a single `next` pointer (the last node holds `NULL`).
2. **Implementation:** Define `struct node { int data; struct node *next; };` and implement `create()`, `insert()`, `delete()`, and `traverse()` (`while (ptr != NULL)`).

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q3(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2022.pdf ':ignore')

---

### Q058: Define Singly Linked List and write an algorithm to count the number of items stored in it :id=q058

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Coding / Long Answer*

**📝 Example PQP Question (Jun 2025 Q3(b)):**

What are singly linked lists ? Write an algorithm to count the number of items stored in a single linked list. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

```c
int countItems(struct node *head) {
    int count = 0;
    struct node *temp = head;
    while (temp != NULL) {
        count++;
        temp = temp->next;
    }
    return count;
}
```
* **Complexity:** $O(n)$ time and $O(1)$ auxiliary space.

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q3(b))](/bca_new/mcs208/pqp/MCS-208_June_2025.pdf ':ignore')

---

### Q059: Define Linked List and write algorithms for inserting and deleting an element in a linked list :id=q059

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Coding / Long Answer*

**💡 Concept in Simple Words:**
A Linked List is a chain of dynamically allocated nodes where each node points to the next—allowing $O(1)$ insertion and deletion once the position is known, without shifting elements in memory.

**📝 Example PQP Question (Dec 2025 Q1(d)):**

What is Link List ? Write algorithms for inserting and deleting element in link list. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definition:** A **Linked List** is a dynamic linear data structure composed of pointer-linked nodes allocated at runtime (`malloc`), where each node stores `data` and a `next` pointer to the subsequent node.
2. **Insertion Algorithm (at Beginning / End):**
```c
void insertAtHead(struct node **head, int val) {
    struct node *newNode = (struct node *)malloc(sizeof(struct node));
    newNode->data = val;
    newNode->next = *head;
    *head = newNode;
}
```
3. **Deletion Algorithm (by Key):**
```c
void deleteByKey(struct node **head, int key) {
    if (*head == NULL) { printf("Underflow\n"); return; }
    struct node *curr = *head, *prev = NULL;
    if (curr->data == key) { *head = curr->next; free(curr); return; }
    while (curr != NULL && curr->data != key) { prev = curr; curr = curr->next; }
    if (curr == NULL) { printf("Not found\n"); return; }
    prev->next = curr->next;
    free(curr);
}
```

</div>

> **🗓️ Asked In Papers:** [Dec 2025 (Q1(d))](/bca_new/mcs208/pqp/MCS-208_Dec_2025.pdf ':ignore')

---

### Q060: Write an algorithm for deleting an element from a Doubly Linked List :id=q060

🟡 **Medium Priority** • **1x (5 marks)** • *Coding / Short Answer*

**📝 Example PQP Question (Jun 2026 Q5(b)):**

Write algorithm for deleting element from a doubly linked list. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

1. If `head == NULL`, print `"Underflow"` and return; otherwise locate target node `curr`.
2. If `curr == head`: update `head = curr->right; if (head != NULL) head->left = NULL;`.
3. Else: update `curr->left->right = curr->right; if (curr->right != NULL) curr->right->left = curr->left;`.
4. Call `free(curr);`.

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q5(b))](/bca_new/mcs208/pqp/MCS-208_June_2026.pdf ':ignore')
