# 07. Queues

> **Syllabus Unit:** Block 2 Unit 5 | **Rank:** #7 | **Frequency Score:** 100 marks | **Coverage:** 9/10 (90%) | **Importance:** High
> **Coverage:** 7 canonical questions (`Q046–Q052`) from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q046: Define Queue and explain operations performed on a Queue (addition and deletion) :id=q046

🟠 **High Priority** • **3x (25 marks)** • *Theory / Coding / Short & Long Answer*

**💡 Concept in Simple Words:**
A Queue works like a ticket counter line (First-In, First-Out): newcomers join at the `rear` (`enqueue`), and people are served from the `front` (`dequeue`).

**📝 Example PQP Question (Dec 2023 Q1(a)):**

Write the operations that are performed on queues. Write an algorithm to delete an element from the queue. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definition:** Linear **FIFO (First-In-First-Out)** list where additions (`enqueue`) happen at `rear` and deletions (`dequeue`) happen at `front`.
2. **Core Operations:** `createQueue()`, `isEmpty()`, `isFull()`, `addQueue`, and `deleteQueue`.
3. **C-Style Enqueue & Dequeue Algorithms:**
```c
void enqueue(int q[], int *rear, int MAX, int item) {
    if (*rear == MAX - 1) { printf("Queue Overflow\n"); return; }
    q[++(*rear)] = item;
}

int dequeue(int q[], int *front, int rear) {
    if (*front > rear || *front == -1) { printf("Queue Underflow\n"); return -1; }
    return q[(*front)++];
}
```

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q1(c))](/bca_new/mcs208/pqp/MCS-208_June_2022.pdf ':ignore'), [Dec 2023 (Q1(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2023.pdf ':ignore'), [Jun 2026 (Q5(a))](/bca_new/mcs208/pqp/MCS-208_June_2026.pdf ':ignore')

---

### Q047: Define Circular Queue, differentiate from linear Queue, and show insert and delete operations :id=q047

🟠 **High Priority** • **2x (20 marks)** • *Theory / Comparison / Coding / Long Answer*

**💡 Concept in Simple Words:**
In a normal linear queue, once `rear` hits the end of the array, you can't add more items even if the front slots are empty. A Circular Queue wraps `MAX - 1` back around to `0` using `% MAX` so empty front slots are reused.

**📝 Example PQP Question (Dec 2024 Q3(b)):**

What is a circular queue ? How does it differ from a queue? Show insert and delete operations in a circular queue with the help of an example. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definition & Advantage:** Wraps `MAX - 1` back to index `0` via modulo arithmetic, eliminating the wasted front slots ("false overflow") of linear queues.
2. **Comparison Table:**

| Feature | Linear Queue | Circular Queue |
| :--- | :--- | :--- |
| **Space Utilization** | Poor (vacated front slots unusable) | Efficient (reuses vacated front slots) |
| **Full Condition** | `rear == MAX - 1` | `(rear + 1) % MAX == front` |
| **Pointer Update** | `rear++`, `front++` | `rear = (rear + 1) % MAX`, `front = (front + 1) % MAX` |

3. **Example Trace (`MAX = 4`, initially `front = -1, rear = -1`):**
   - `enqueue(10)` $\rightarrow$ `front = 0, rear = 0`, `cq = [10, -, -, -]`
   - `enqueue(20), enqueue(30), enqueue(40)` $\rightarrow$ `front = 0, rear = 3`, `cq = [10, 20, 30, 40]` (Queue Full: `(3+1)%4 == 0`)
   - `dequeue()` $\rightarrow$ removes `10`, `front = 1, rear = 3`, `cq = [-, 20, 30, 40]`
   - `enqueue(50)` $\rightarrow$ `rear = (3 + 1) % 4 = 0`, `cq[0] = 50`, `cq = [50, 20, 30, 40]` (reuses slot `0`!).

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q5(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2021.pdf ':ignore'), [Dec 2024 (Q3(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2024.pdf ':ignore')

---

### Q048: Define Queue, its properties, and describe implementation of a Queue using Linked List :id=q048

🟠 **High Priority** • **2x (20 marks)** • *Theory / Coding / Long Answer*

**💡 Concept in Simple Words:**
Keep two pointers—`front` and `rear`—on a singly linked list. Adding a node attaches it to `rear->next`, and removing a node frees `front` and advances `front = front->next`, with no fixed array limit.

**📝 Example PQP Question (Dec 2025 Q2(b)):**

What is queue data structure ? What are its properties? Implement queue using linked list. Make necessary assumptions. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Properties:** FIFO ordering, two active ends (`front`, `rear`), dynamic heap allocation eliminating fixed array overflow.
2. **C-Style Linked Implementation:**
```c
struct node { int data; struct node *next; };
struct node *front = NULL, *rear = NULL;

void enqueue(int val) {
    struct node *newNode = (struct node *)malloc(sizeof(struct node));
    newNode->data = val; newNode->next = NULL;
    if (rear == NULL) { front = rear = newNode; }
    else { rear->next = newNode; rear = newNode; }
}

int dequeue() {
    if (front == NULL) { printf("Underflow\n"); return -1; }
    struct node *temp = front;
    int val = temp->data;
    front = front->next;
    if (front == NULL) rear = NULL;
    free(temp);
    return val;
}
```

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q1(b))](/bca_new/mcs208/pqp/MCS-208_June_2025.pdf ':ignore'), [Dec 2025 (Q2(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2025.pdf ':ignore')

---

### Q049: Define Dequeue (Double-Ended Queue) and differentiate it from a Queue :id=q049

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Comparison / Long Answer*

**📝 Example PQP Question (Jun 2022 Q5(a)):**

What is a Dequeue ? How does it differ from a Queue ? (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Dequeue:** A double-ended queue permitting insertions and deletions at **both** `front` and `rear`, with **input-restricted** (insert at one end, delete at both) and **output-restricted** (delete at one end, insert at both) variants.
2. **Difference from Queue:** A standard queue enforces strict FIFO (`insert` at `rear`, `delete` at `front`), whereas a Dequeue supports `add_front`, `add_rear`, `delete_front`, and `delete_rear`.

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q5(a))](/bca_new/mcs208/pqp/MCS-208_June_2022.pdf ':ignore')

---

### Q050: Define Queue and write an algorithm for implementation of a Queue :id=q050

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Coding / Long Answer*

**💡 Concept in Simple Words:**
Use a fixed array with `front = 0` and `rear = -1`. New items increment `rear`, and removed items increment `front`.

**📝 Example PQP Question (Jun 2023 Q2(a)):**

What is a queue? Write an algorithm for implementation of a queue. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definition:** A Queue is a linear **FIFO (First-In-First-Out)** data structure where insertions (`enqueue`) occur at the `rear` end and deletions (`dequeue`) occur at the `front` end.
2. **C-Style Array Implementation:**
```c
#define MAX 10
int q[MAX], front = 0, rear = -1;

void enqueue(int item) {
    if (rear == MAX - 1) {
        printf("Queue Overflow\n");
        return;
    }
    q[++rear] = item;
}

int dequeue() {
    if (front > rear) {
        printf("Queue Underflow\n");
        return -1;
    }
    return q[front++];
}

void display() {
    if (front > rear) { printf("Queue is empty\n"); return; }
    for (int i = front; i <= rear; i++) printf("%d ", q[i]);
    printf("\n");
}
```

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q2(a))](/bca_new/mcs208/pqp/MCS-208_June_2023.pdf ':ignore')

---

### Q051: Explain the process of implementing two queues in an array :id=q051

🟡 **Medium Priority** • **1x (10 marks)** • *Coding / Diagram / Long Answer*

**💡 Concept in Simple Words:**
Either split the array in half (`0..m/2-1` and `m/2..m-1`) or grow Queue 1 from the left end and Queue 2 from the right end toward the center so they share free space dynamically.

**📝 Example PQP Question (Jun 2024 Q2(a)):**

Explain the process of implementing two queues in an array. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Approach 1 — Segmented Multi-Queue (IGNOU Block-2):**
   - Partition an `m`-element array `Q[0..m-1]` into two fixed halves: `Q1` uses `0..m/2-1` (`front1 = 0, rear1 = -1`) and `Q2` uses `m/2..m-1` (`front2 = m/2, rear2 = m/2 - 1`).
   - Overflow occurs for `Q1` when `rear1 == m/2 - 1` and for `Q2` when `rear2 == m - 1`.
2. **Approach 2 — Space-Optimal Opposite-Ends Growth:**
   - Grow `Q1` from index `0` rightward (`rear1++`) and `Q2` from index `m - 1` leftward (`rear2--`).
   - Overflow occurs only when `rear1 + 1 == rear2`, maximizing shared array space:
```c
void enqueue1(int Q[], int *rear1, int rear2, int x) {
    if (*rear1 + 1 == rear2) { printf("Overflow\n"); return; }
    Q[++(*rear1)] = x;
}
void enqueue2(int Q[], int rear1, int *rear2, int x) {
    if (rear1 + 1 == *rear2) { printf("Overflow\n"); return; }
    Q[--(*rear2)] = x;
}
```

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q2(a))](/bca_new/mcs208/pqp/MCS-208_June_2024.pdf ':ignore')

---

### Q052: Write an algorithm for deleting an element from a Circular Queue :id=q052

🟡 **Medium Priority** • **1x (5 marks)** • *Coding / Short Answer*

**📝 Example PQP Question (Jun 2026 Q2(b)):**

Write algorithm for deleting element from a circular queue. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

```c
int deleteCircularQueue(int cq[], int *front, int *rear, int MAX) {
    if (*front == -1) { printf("Queue Underflow\n"); return -1; }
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

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q2(b))](/bca_new/mcs208/pqp/MCS-208_June_2026.pdf ':ignore')
