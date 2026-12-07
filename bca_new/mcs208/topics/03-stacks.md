# 03. Stacks

> **Syllabus Unit:** Block 2 Unit 4 | **Rank:** #3 | **Frequency Score:** 155 marks | **Coverage:** 9/10 (90%) | **Importance:** Very High
> **Coverage:** 6 canonical questions (`Q017–Q022`) from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q017: Convert given Infix arithmetic expression to Postfix and Prefix notation using Stack :id=q017

🔴 **Very High Priority** • **7x (70 marks)** • *Numerical / Compulsory Workhorse*

**💡 Concept in Simple Words:**
Use a Stack as a temporary parking lot for operators. Operands go straight to output; higher-precedence operators (`^` > `* /` > `+ -`) push onto the stack, and lower-precedence incoming operators pop higher/equal ones out first.

**📝 Example PQP Question (Jun 2026 Q2(c)):**

Convert the following infix-expression into prefix and postfix expressions: `(a+(b*c)*(d/e))` (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Precedence & Associativity Rules:**
   - Parentheses `(...)` highest; `^` exponentiation highest operator (**right-associative**); `*` and `/` medium (**left-associative**); `+` and `-` lowest (**left-associative**).
2. **Infix to Postfix (Shunting-Yard):**
   - Scan left-to-right: operands go to output, `(` pushes to stack, `)` pops until `(`, and operators pop stack operators of greater or equal precedence (strictly greater for `^`) before pushing.
3. **Infix to Prefix:**
   - Reverse the infix string (swapping `(` and `)`), apply postfix conversion (popping strictly higher precedence, or equal for `^`), and reverse the final string.
4. **Verified Answers Across All 7 Sessions (8 Expressions):**

| Session (Q#) | Infix Expression | Postfix Result | Prefix Result (if asked) |
| :--- | :--- | :--- | :--- |
| **Dec 2022 (`Q1(d)`)** | `(a+b)/(c-d)` | `ab+cd-/` | *(not asked)* |
| **Jun 2023 (`Q1(d)`)** | `(a-b)(c+d)` *(implicit `*`)* | `ab-cd+*` | *(not asked)* |
| **Dec 2023 (`Q1(d)`)** | `a+(b*c+d)/e` | `abc*d+e/+` | *(not asked)* |
| **Jun 2024 (`Q1(d)`)** | `a+b*c-d/e*f` | `abc*+de/f*-` | *(not asked)* |
| **Dec 2024 (`Q1(c)`)** | `(a*(b+c))/(d-e)` | `abc+*de-/` | `/*a+bc-de` |
| **Jun 2025 (`Q5(a)(i)`)** | `(a*b^c)/(d-e)` | `abc^*de-/` | *(not asked)* |
| **Jun 2025 (`Q5(a)(ii)`)** | `(a+b)(c+d^e)` *(implicit `*`)* | `ab+cde^+*` | *(not asked)* |
| **Jun 2026 (`Q2(c)`)** | `(a+(b*c)*(d/e))` | `abc*de/*+` | `+a**bc/de` |

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q1(d))](/bca_new/mcs208/pqp/MCS-208_Dec_2022.pdf ':ignore'), [Jun 2023 (Q1(d))](/bca_new/mcs208/pqp/MCS-208_June_2023.pdf ':ignore'), [Dec 2023 (Q1(d))](/bca_new/mcs208/pqp/MCS-208_Dec_2023.pdf ':ignore'), [Jun 2024 (Q1(d))](/bca_new/mcs208/pqp/MCS-208_June_2024.pdf ':ignore'), [Dec 2024 (Q1(c))](/bca_new/mcs208/pqp/MCS-208_Dec_2024.pdf ':ignore'), [Jun 2025 (Q5(a))](/bca_new/mcs208/pqp/MCS-208_June_2025.pdf ':ignore'), [Jun 2026 (Q2(c))](/bca_new/mcs208/pqp/MCS-208_June_2026.pdf ':ignore')

---

### Q018: Define Stack and implement Stack using Arrays with advantages and limitations :id=q018

🔴 **Very High Priority** • **4x (40 marks)** • *Coding / Theory / Long Answer*

**💡 Concept in Simple Words:**
A Stack is like a stack of plates (Last-In, First-Out). Using an array gives instant $O(1)$ access with zero pointer overhead, but you must guess the maximum size upfront.

**📝 Example PQP Question (Jun 2025 Q3(a)):**

Explain stack implementation using an array. What are the advantages and limitations of this approach? Illustrate it with the help of an example. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definition:** Linear **LIFO (Last-In-First-Out)** data structure where insertion (`push`) and deletion (`pop`) occur only at `top`.
2. **C-Style Array Implementation:**
```c
#define MAX 5
int stack[MAX], top = -1;

void push(int x) {
    if (top == MAX - 1) printf("Stack Overflow\n");
    else stack[++top] = x;
}

int pop() {
    if (top == -1) { printf("Stack Underflow\n"); return -1; }
    return stack[top--];
}

void display() {
    for (int i = top; i >= 0; i--) printf("%d ", stack[i]);
    printf("\n");
}
```
3. **Example Trace:**
   - `push(10)` $\rightarrow$ `top = 0`, `stack = [10]`
   - `push(20)` $\rightarrow$ `top = 1`, `stack = [10, 20]`
   - `push(30)` $\rightarrow$ `top = 2`, `stack = [10, 20, 30]`
   - `pop()` $\rightarrow$ returns `30`, `top = 1`, `stack = [10, 20]`
4. **Advantages & Limitations:**
   - **Advantages:** Fast $O(1)$ indexing, simple implementation, zero pointer memory overhead.
   - **Limitations:** Fixed compile-time capacity causes Stack Overflow when full or wasted memory when underutilized.

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q2(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2022.pdf ':ignore'), [Jun 2024 (Q1(a))](/bca_new/mcs208/pqp/MCS-208_June_2024.pdf ':ignore'), [Jun 2025 (Q3(a))](/bca_new/mcs208/pqp/MCS-208_June_2025.pdf ':ignore'), [Dec 2025 (Q1(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2025.pdf ':ignore')

---

### Q019: Define Stack and explain basic operations (Push and Pop) performed on a stack :id=q019

🟠 **High Priority** • **2x (20 marks)** • *Theory / Coding / Long Answer*

**💡 Concept in Simple Words:**
Every stack revolves around `push` (place on top), `pop` (remove from top), `peek` (inspect top), and `isEmpty`/`isFull` boundary checks.

**📝 Example PQP Question (Dec 2022 Q1(a)):**

Explain the operations that are performed on Stacks. Write an algorithm to push an element to the stack. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Core Operations:** `createStack()`, `push(item)` (insert at top after overflow check), `pop()` (remove top after underflow check), `peek()`, and `isEmpty()` / `isFull()`.
2. **Push Algorithm:**
```c
void push(int arr[], int *tos, int MAXSTACK, int value) {
    if (*tos >= MAXSTACK - 1) {
        printf("Stack Overflow\n");
        return;
    }
    *tos = *tos + 1;
    arr[*tos] = value;
}
```

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q1(c))](/bca_new/mcs208/pqp/MCS-208_Dec_2021.pdf ':ignore'), [Dec 2022 (Q1(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2022.pdf ':ignore')

---

### Q020: Explain the process of implementing two stacks in a single-dimensional array :id=q020

🟡 **Medium Priority** • **1x (10 marks)** • *Coding / Diagram / Long Answer*

**💡 Concept in Simple Words:**
Start Stack A at the left end (`0`) growing right, and Stack B at the right end (`m-1`) growing left—they only overflow when their tops collide in the middle!

**📝 Example PQP Question (Dec 2023 Q2(a)):**

Explain the process of implementing two stacks in a single dimensional array. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Space-Optimal Design:** Allocate `X[0..m-1]`. Grow **Stack A** left-to-right (`topA = -1`, increments on push) and **Stack B** right-to-left (`topB = m`, decrements on push).
2. **Overflow Condition:** Occurs only when `topA + 1 == topB`, maximizing shared memory utilization.
```c
void pushA(int val) {
    if (topA + 1 == topB) { printf("Overflow\n"); return; }
    X[++topA] = val;
}
void pushB(int val) {
    if (topA + 1 == topB) { printf("Overflow\n"); return; }
    X[--topB] = val;
}
```

</div>

> **🗓️ Asked In Papers:** [Dec 2023 (Q2(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2023.pdf ':ignore')

---

### Q021: Explain Stack implementation using a Linked List :id=q021

🟡 **Medium Priority** • **1x (10 marks)** • *Coding / Long Answer*

**💡 Concept in Simple Words:**
Treat the head pointer `tos` as the top of the stack—pushing allocates a new node at the front, and popping frees the front node, so the stack grows dynamically without fixed-size limits.

**📝 Example PQP Question (Dec 2024 Q4(a)):**

Explain stack implementation using a linked list. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Node Structure:** `struct node { int data; struct node *next; };` with `tos` pointing to the head.
2. **Push & Pop ($O(1)$):**
```c
void push(int val) {
    struct node *temp = (struct node *)malloc(sizeof(struct node));
    temp->data = val;
    temp->next = tos;
    tos = temp;
}
int pop() {
    if (tos == NULL) { printf("Stack Underflow\n"); return -1; }
    struct node *temp = tos;
    int val = temp->data;
    tos = tos->next;
    free(temp);
    return val;
}
```

</div>

> **🗓️ Asked In Papers:** [Dec 2024 (Q4(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2024.pdf ':ignore')

---

### Q022: Define Stack and write an algorithm to check whether a stack is empty or not :id=q022

🟡 **Medium Priority** • **1x (5 marks)** • *Theory / Coding / Short Answer*

**💡 Concept in Simple Words:**
If the `top` index is still at its initial sentinel (`-1` for 0-indexed, or `0` for 1-indexed), the stack has zero elements.

**📝 Example PQP Question (Jun 2026 Q1(b)):**

What is stack? Write algorithm to check whether stack is empty or not. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definition:** LIFO linear structure allowing insertions and deletions only at `top`.
2. **C-Style `isEmpty` Check:**
```c
int isEmpty(int top) {
    if (top == -1) // use top == 0 if 1-indexed as in IGNOU Block-2
        return 1;  // Stack is empty
    else
        return 0;  // Stack is not empty
}
```

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q1(b))](/bca_new/mcs208/pqp/MCS-208_June_2026.pdf ':ignore')
