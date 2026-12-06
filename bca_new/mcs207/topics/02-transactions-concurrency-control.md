# 02. Transactions and Concurrency Control

> **Syllabus Units:** Block 3 Unit 10 | **Rank:** #2 | **Frequency Score:** 181.0 marks | **Coverage:** 10/10 (100%) | **Importance:** Very High
> **Coverage:** 9 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q015: Define a transaction in DBMS and explain the ACID properties of transactions with examples :id=q015

🔴 **Very High Priority** • **8x (53 marks)** • *Long Answer / Short Answer*

**💡 Concept in Simple Words:**

A Transaction wraps a multi-step action (like debiting Account A and crediting Account B) into an indivisible unit, and **ACID** guarantees it is all-or-nothing, valid, isolated from other users, and permanently saved.

**📝 Example PQP Question (Jun 2026 Q3(c)):**

What is a transaction in DBMS? List the properties of transactions. When the transactions are said to be concurrent ? (4 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Transaction:** A logical unit of work consisting of one or more database `Read`/`Write` operations that transforms the database from one consistent state to another (e.g., transferring ₹5,000 from Account A to Account B).
- **ACID Properties:**
  1. **Atomicity:** All operations commit together or all roll back on failure.
  2. **Consistency:** Preserves all database integrity constraints before and after execution.
  3. **Isolation:** Concurrent transactions do not observe each other's uncommitted intermediate states.
  4. **Durability:** Committed changes survive system crashes via non-volatile logs.
- **Concurrent Transactions:** Two or more transactions are **concurrent** when their operations interleave in time on shared data items before either finishes.

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q2(c))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2022 (Q4(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2023 (Q1(c))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Jun 2024 (Q4(a))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Dec 2024 (Q1(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Jun 2025 (Q4(a))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Dec 2025 (Q1(e))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore'), [Jun 2026 (Q3(c))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q016: Explain locking, lock types, and the Two-Phase Locking (2PL) protocol with an example/diagram :id=q016

🔴 **Very High Priority** • **6x (33 marks)** • *Theory / Diagram*

**💡 Concept in Simple Words:**

A lock is like a door latch: many transactions can hold a **Shared lock** to read at once, but only one can hold an **Exclusive lock** to write. **Two-Phase Locking (2PL)** acquires all locks first (Growing) and only releases them afterward (Shrinking) to prevent conflicts.

**📝 Example PQP Question (Jun 2025 Q4(b)):**

What is a lock? Why are locks used ? Explain the two phase locking protocol with the help of an example. (7 marks)

<div class="q-example-answer">

**✅ Answer:**

- **What is a Lock & Why Used:** A lock is a synchronization variable associated with a data item to control concurrent access and prevent anomalies (lost update, dirty read).
  - **Shared Lock (`S`):** Allows multiple transactions to read simultaneously.
  - **Exclusive Lock (`X`):** Grants one transaction exclusive read/write access.
- **Two-Phase Locking (2PL) Protocol:** Every transaction operates in two phases:
  1. **Growing Phase:** Acquires locks (`S` or `X`), releases none.
  2. **Shrinking Phase:** Releases locks, acquires no new locks.
- **Example:** `T1: Lock-S(A) → Read(A) → Lock-X(B) → Write(B) → Unlock(A) → Unlock(B)` follows 2PL (all locks acquired before the first `Unlock`), guaranteeing **conflict serializability**.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q5(d))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2022 (Q4(c))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2022 (Q1(c)(ii))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2023 (Q4(a)(ii))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Dec 2023 (Q3(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Jun 2025 (Q4(b))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q017: Explain the problems/anomalies associated with concurrent transaction execution (lost update, dirty read, unrepeatable read) with examples :id=q017

🔴 **Very High Priority** • **4x (39 marks)** • *Long Answer / Theory*

**💡 Concept in Simple Words:**

When transactions run simultaneously without locks, three classic bugs happen: two edits overwrite each other (**Lost Update**), one reads uncommitted data that later rolls back (**Dirty Read**), or reading the same row twice gives different results (**Unrepeatable Read**).

**📝 Example PQP Question (Dec 2025 Q4(a)):**

What is a transaction schedule in the context of concurrent transactions ? Explain the following anomalies/problems of concurrent transactions with the help of an example of each :
(i) Cost update anomaly
(ii) Unrepeatable read anomaly
(iii) Dirty read anomaly (10 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Transaction Schedule:** A chronological sequence of operations (`Read`, `Write`, `Commit`, `Abort`) from a set of concurrent transactions.
- **(i) Lost Update Anomaly** *(printed as "Cost update anomaly" in Dec 2025)*: Two transactions read the same item and overwrite each other's updates.
  - *Example:* $T_1$ reads `Bal=1000`, $T_2$ reads `Bal=1000`; $T_1$ writes `Bal=1500`, then $T_2$ writes `Bal=800`—$T_1$'s deposit is lost.
- **(ii) Unrepeatable Read:** A transaction reads the same item twice and gets different values because another transaction modified and committed it in between.
  - *Example:* $T_1$ reads `Bal=1000`; $T_2$ writes `Bal=1200` and commits; $T_1$ re-reads `Bal=1200`.
- **(iii) Dirty Read:** A transaction reads an uncommitted value written by another transaction that later aborts.
  - *Example:* $T_1$ writes `Bal=500` (uncommitted); $T_2$ reads `500`; $T_1$ aborts and rolls back to `1000`, leaving $T_2$ with invalid data.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q1(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2022 (Q1(c))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2023 (Q3(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Dec 2025 (Q4(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q018: Differentiate between serial and serializable schedules, explain conflict-serializability testing (including Schedule A), and describe the role of locks :id=q018

🔴 **Very High Priority** • **4x (21 marks)** • *Numerical / Comparison*

**💡 Concept in Simple Words:**

A **Serial Schedule** runs transactions one after another (safe but slow). A **Serializable Schedule** interleaves them for speed while still producing the exact same final result—verified by checking that the precedence graph has no cycles.

**📝 Example PQP Question (Jun 2026 Q4(a)):**

Differentiate between serial schedule and serializable schedule. How can it be assured that a schedule is serializable or not? Describe the role of locks in assuring serializability. (8 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Serial vs. Serializable Schedule:**
   - **Serial Schedule:** Transactions run strictly one after another with zero interleaving (always consistent, low throughput).
   - **Serializable Schedule:** Concurrent operations interleave for higher throughput while producing the exact same final state as some serial schedule.
2. **Assuring Serializability (Precedence Graph):**
   - Create a node for each transaction $T_i$ and draw a directed edge $T_i \to T_j$ for every conflicting pair (`Read-Write`, `Write-Read`, or `Write-Write` on the same item) where $T_i$ precedes $T_j$.
   - The schedule is **conflict-serializable** iff the precedence graph is **acyclic**.
3. **Role of Locks:** Protocols like **Two-Phase Locking (2PL)** restrict lock acquisition/release order so that conflicting operations always induce an acyclic precedence graph, automatically guaranteeing conflict serializability.

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q4(a)(i))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Dec 2023 (Q1(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Jun 2024 (Q5(iii))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Jun 2026 (Q4(a))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q019: Explain deadlock in DBMS and deadlock prevention schemes such as Wound-Wait :id=q019

🟡 **Medium Priority** • **2x (9 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

**Wound-Wait** prevents deadlocks using transaction timestamps (age): an older transaction forces a younger one to abort and restart (*wounds* it), while a younger transaction patiently *waits* for an older one—so a circular wait can never form.

**📝 Example PQP Question (Jun 2026 Q5(a)):**

Write short notes on following : (a) Wound-wait scheme for Deadlocks (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Overview:** **Wound-Wait** is a **preemptive**, timestamp-based deadlock prevention scheme where each transaction $T_i$ gets a unique timestamp $TS(T_i)$ at startup (smaller timestamp = older transaction).
- **Rule when $T_i$ requests a lock held by $T_j$:**
  - If $TS(T_i) < TS(T_j)$ (**$T_i$ is older**): $T_i$ **wounds** (aborts/rolls back) $T_j$, takes the lock, and $T_j$ restarts later with its **original** timestamp.
  - If $TS(T_i) > TS(T_j)$ (**$T_i$ is younger**): $T_i$ **waits** for $T_j$ to release the lock.
- **Why Deadlock-Free:** Wait-for edges only point from younger to older transactions, so no cycle can ever form.

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q5(d))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Jun 2026 (Q5(a))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q020: Construct serializable and lost-update execution schedules for given concurrent transactions TA, TB, and TC :id=q020

🟡 **Medium Priority** • **1x (10 marks)** • *Numerical*

**💡 Concept in Simple Words:**

Constructing concurrent schedules shows in practice how interleaving the same transactions can either stay **serializable** (safe) or cause a **Lost Update** when two writes overwrite each other.

**📝 Example PQP Question (Jun 2025 Q1(c)):**

Consider the following three transactions : (5+5=10 marks)TA​TB​TC​READ AREAD BREAD AA = A + 100B = B - 100A = A + 200WRITE AWRITE BWRITE AAssume that the three transactions $T_A$, $T_B$ and $T_C$ are executed concurrently. Show the execution schedules of these transactions for the following:
(i) The schedule is serializable with transaction sequence $T_A$, $T_C$ and $T_B$
(ii) The schedule which results in lost update problem.

<div class="q-example-answer">

**✅ Answer:**

**(i) Serializable Schedule with Sequence $T_A \to T_C \to T_B$ (5 marks):**
- Note that $T_B$ accesses `B` (disjoint from `A`), while $T_A$ and $T_C$ both access `A`. To match the serial order $T_A \to T_C \to T_B$, all of $T_A$'s operations on `A` must precede $T_C$'s operations on `A`, while $T_B$ can interleave:
  1. $T_A$: `READ A`
  2. $T_B$: `READ B`
  3. $T_A$: `A = A + 100`
  4. $T_A$: `WRITE A`
  5. $T_C$: `READ A`
  6. $T_B$: `B = B - 100`
  7. $T_C$: `A = A + 200`
  8. $T_B$: `WRITE B`
  9. $T_C$: `WRITE A`
- Precedence graph has only $T_A \to T_C$ (acyclic), equivalent to $T_A, T_C, T_B$.

**(ii) Schedule Resulting in Lost Update Problem (5 marks):**
- Interleaving $T_A$ and $T_C$ so both read the initial value of `A` before either writes:
  1. $T_A$: `READ A`
  2. $T_C$: `READ A`
  3. $T_A$: `A = A + 100`
  4. $T_C$: `A = A + 200`
  5. $T_A$: `WRITE A`
  6. $T_C$: `WRITE A` *(overwrites $T_A$'s `+100` update—Lost Update!)*
  7. $T_B$: `READ B` → `B = B - 100` → `WRITE B`

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q1(c))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q021: Explain the execution states of a transaction with a diagram, and define lost update and unrepeatable read problems with examples :id=q021

🟡 **Medium Priority** • **1x (10 marks)** • *Diagram / Long Answer*

**💡 Concept in Simple Words:**

A transaction moves through a lifecycle from **Active** (running) to **Partially Committed** (last step done) and **Committed** (saved permanently), or **Failed → Aborted** if an error forces a rollback.

**📝 Example PQP Question (Dec 2024 Q4(a)):**

Explain the states of a transaction execution with the help of a diagram. Also define the lost update and unrepeatable reads problems of concurrent execution of transactions with the help of an example of each. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Transaction Execution States:**
   - **Active:** Initial state while executing `Read`/`Write` operations.
   - **Partially Committed:** After the final statement executes, before updates are flushed to stable storage.
   - **Committed:** Updates are permanently saved to disk/log.
   - **Failed:** Normal execution can no longer proceed (error/abort).
   - **Aborted:** Rolled back to prior consistent state using log; either restarted or killed.
   - *Flow:* `Active → Partially Committed → Committed` OR `Active/Partially Committed → Failed → Aborted`.
2. **Lost Update:** $T_1$ and $T_2$ both read `X=100`; $T_1$ writes `X=150`, then $T_2$ writes `X=80`, losing $T_1$'s update.
3. **Unrepeatable Read:** $T_1$ reads `X=100`; $T_2$ updates `X=200` and commits; $T_1$ re-reads `X=200` within the same transaction.

</div>

> **🗓️ Asked In Papers:** [Dec 2024 (Q4(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q022: Briefly discuss the optimistic concurrency control technique :id=q022

⚪ **Low Priority** • **1x (4 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

Optimistic Concurrency Control skips locks while reading and working, assuming conflicts are rare—then checks right before committing (Validation phase) whether anyone else changed the data.

**📝 Example PQP Question (Jun 2026 Q4(c)):**

Briefly discuss optimistic concurrency control technique. (4 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Concept:** **Optimistic Concurrency Control (OCC)** assumes conflicts are rare, so transactions execute without acquiring locks during read/compute phases and check for conflicts only at commit time.
- **Three Phases:**
  1. **Read Phase:** Transaction reads data from DB into private local workspace and performs all writes locally.
  2. **Validation Phase:** At commit, DBMS checks timestamps/read-write sets against concurrent transactions to ensure serializability.
  3. **Write Phase:** If validation succeeds, local updates are written to the database; if it fails, the transaction is **aborted** and restarted.

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q4(c))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q023: Define a transaction in DBMS with an example :id=q023

⚪ **Low Priority** • **1x (2 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

Think of a Transaction as a single banking task (transferring money) that must leave the database consistent; concurrent execution interleaves multiple tasks for speed while ACID keeps them safe.

**📝 Example PQP Question (Dec 2022 Q1(c)(i)):**

Explain the following terms in the context of DBMS, with the help of an example for each : (i) Transaction (2 marks out of 10)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** A **Transaction** is a single logical unit of database execution that accesses and possibly updates data items while preserving consistency (ACID).
- **Example:** Transferring ₹2,000 from `Acc_1` to `Acc_2`:
  ```text
  Read(Acc_1); Acc_1 = Acc_1 - 2000; Write(Acc_1);
  Read(Acc_2); Acc_2 = Acc_2 + 2000; Write(Acc_2);
  Commit;
  ```

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q1(c)(i))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore')
