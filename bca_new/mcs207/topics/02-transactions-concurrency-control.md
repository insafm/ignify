# 02. Transactions and Concurrency Control

> **Syllabus Units:** Block 3 Unit 10 | **Rank:** #2 | **Frequency Score:** 181.0 marks | **Coverage:** 10/10 (100%) | **Importance:** Very High
> **Coverage:** 9 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q015: Define a transaction in DBMS and explain the ACID properties of transactions with examples :id=q015

🔴 **Very High Priority** • **8x (53 marks)** • *Long Answer / Short Answer*

**💡 Concept in Simple Words:**

- **Transaction Definition:** A logical unit of work comprising one or more database read/write operations that transforms the database from one consistent state to another (e.g., transferring ₹5,000 from Account A to Account B: Read(A); A=A-5000; Write(A); Read(B); B=B+5000; Write(B)).
- **Atomicity (All-or-Nothing):** Either all operations commit or all are rolled back on failure (if crash occurs after debiting A before crediting B, A is restored).
- **Consistency:** Preserves database integrity invariants before and after execution (A + B remains constant).
- **Isolation:** Concurrent transactions execute without interfering with each other's intermediate states (no dirty reads of A mid-transfer).
- **Durability:** Once committed, changes survive system crashes via non-volatile transaction logs.
- **Concurrent Execution Condition (Jun 2026 Q3(c)):** Transactions are concurrent when their operations interleave in time on shared data items before either finishes.

**📝 Example PQP Question (Jun 2026 Q3(c)):**

What is a transaction in DBMS? List the properties of transactions. When the transactions are said to be concurrent ? (4 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Transaction Definition:** A logical unit of work comprising one or more database read/write operations that transforms the database from one consistent state to another (e.g., transferring ₹5,000 from Account A to Account B: Read(A); A=A-5000; Write(A); Read(B); B=B+5000; Write(B)).
- **Atomicity (All-or-Nothing):** Either all operations commit or all are rolled back on failure (if crash occurs after debiting A before crediting B, A is restored).
- **Consistency:** Preserves database integrity invariants before and after execution (A + B remains constant).
- **Isolation:** Concurrent transactions execute without interfering with each other's intermediate states (no dirty reads of A mid-transfer).
- **Durability:** Once committed, changes survive system crashes via non-volatile transaction logs.
- **Concurrent Execution Condition (Jun 2026 Q3(c)):** Transactions are concurrent when their operations interleave in time on shared data items before either finishes.

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q2(c))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2022 (Q4(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2023 (Q1(c))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Jun 2024 (Q4(a))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Dec 2024 (Q1(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Jun 2025 (Q4(a))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Dec 2025 (Q1(e))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore'), [Jun 2026 (Q3(c))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q016: Explain locking, lock types, and the Two-Phase Locking (2PL) protocol with an example/diagram :id=q016

🔴 **Very High Priority** • **6x (33 marks)** • *Theory / Diagram*

**💡 Concept in Simple Words:**

- **Lock Purpose:** Prevents conflicting concurrent accesses to a data item $X$, enforcing isolation and serializability.
- **Lock Types:** Shared Lock (S-Lock / lock-S(X)) allows concurrent reads but blocks writes; Exclusive Lock (X-Lock / lock-X(X)) grants sole read+write access. Compatibility: (S, S) is compatible; (S, X), (X, S), and (X, X) conflict.
- **Two-Phase Locking (2PL) Protocol:** Every transaction operates in two distinct phases: (1) Growing Phase — acquires locks only (cannot release any lock), and (2) Shrinking Phase — releases locks only (cannot acquire any new lock).2PL Properties: Guarantees conflict serializability (ordered by lock points), though basic 2PL can still suffer from deadlocks and cascading aborts (prevented by Strict 2PL, which holds all X-locks until COMMIT/ABORT).

**📝 Example PQP Question (Jun 2025 Q4(b)):**

What is a lock? Why are locks used ? Explain the two phase locking protocol with the help of an example. (7 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Lock Purpose:** Prevents conflicting concurrent accesses to a data item $X$, enforcing isolation and serializability.
- **Lock Types:** Shared Lock (S-Lock / lock-S(X)) allows concurrent reads but blocks writes; Exclusive Lock (X-Lock / lock-X(X)) grants sole read+write access. Compatibility: (S, S) is compatible; (S, X), (X, S), and (X, X) conflict.
- **Two-Phase Locking (2PL) Protocol:** Every transaction operates in two distinct phases: (1) Growing Phase — acquires locks only (cannot release any lock), and (2) Shrinking Phase — releases locks only (cannot acquire any new lock).2PL Properties: Guarantees conflict serializability (ordered by lock points), though basic 2PL can still suffer from deadlocks and cascading aborts (prevented by Strict 2PL, which holds all X-locks until COMMIT/ABORT).

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q5(d))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2022 (Q4(c))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2022 (Q1(c)(ii))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2023 (Q4(a)(ii))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Dec 2023 (Q3(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Jun 2025 (Q4(b))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q017: Explain the problems/anomalies associated with concurrent transaction execution (lost update, dirty read, unrepeatable read) with examples :id=q017

🔴 **Very High Priority** • **4x (39 marks)** • *Long Answer / Theory*

**💡 Concept in Simple Words:**

- **Why Concurrency is Needed:** Increases CPU/I/O throughput and reduces response time by interleaving disk I/O with CPU work.Lost Update Anomaly (printed as "Cost update anomaly" typo in Dec 2025 Q4(a)(i)): $T_1$ and $T_2$ both read initial X = 100. $T_1$ computes 100 + 50 and writes 150; $T_2$ computes 100 - 20 and writes 80, silently overwriting $T_1$'s update.
- **Dirty Read (Temporary Update):** $T_1$ writes X = 200, $T_2$ reads X = 200, then $T_1$ aborts and rolls back X to 100—leaving $T_2$ with invalid uncommitted data.
- **Unrepeatable Read (Inconsistent Retrieval):** $T_1$ reads X = 100, $T_2$ modifies X = 150 and commits, and $T_1$ re-reads X within the same transaction getting 150 instead of 100.

**📝 Example PQP Question (Dec 2025 Q4(a)):**

What is a transaction schedule in the context of concurrent transactions ? Explain the following anomalies/problems of concurrent transactions with the help of an example of each :
(i) Cost update anomaly
(ii) Unrepeatable read anomaly
(iii) Dirty read anomaly (10 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Why Concurrency is Needed:** Increases CPU/I/O throughput and reduces response time by interleaving disk I/O with CPU work.Lost Update Anomaly (printed as "Cost update anomaly" typo in Dec 2025 Q4(a)(i)): $T_1$ and $T_2$ both read initial X = 100. $T_1$ computes 100 + 50 and writes 150; $T_2$ computes 100 - 20 and writes 80, silently overwriting $T_1$'s update.
- **Dirty Read (Temporary Update):** $T_1$ writes X = 200, $T_2$ reads X = 200, then $T_1$ aborts and rolls back X to 100—leaving $T_2$ with invalid uncommitted data.
- **Unrepeatable Read (Inconsistent Retrieval):** $T_1$ reads X = 100, $T_2$ modifies X = 150 and commits, and $T_1$ re-reads X within the same transaction getting 150 instead of 100.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q1(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2022 (Q1(c))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2023 (Q3(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Dec 2025 (Q4(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q018: Differentiate between serial and serializable schedules, explain conflict-serializability testing (including Schedule A), and describe the role of locks :id=q018

🔴 **Very High Priority** • **4x (21 marks)** • *Numerical / Comparison*

**💡 Concept in Simple Words:**

- **Serial vs. Serializable Schedule:** A serial schedule runs transactions strictly one after another with zero interleaving. A serializable schedule interleaves operations concurrently yet produces the exact same final state as some serial schedule.
- **Testing Serializability (Precedence Graph):** Create a node for each transaction $T_i$. Add directed edge $T_i \rightarrow T_j$ whenever $T_i$ executes a conflicting operation (R-W, W-R, or W-W on the same item $X$) before $T_j$. The schedule is conflict-serializable iff the graph has no cycles.
- **Solution for Dec 2023 Q1(b) Schedule A:** $T_1$ executes Read(X), $T_2$ executes Read(X), $T_1$ executes Write(Y), $T_2$ executes Write(Y), followed by Commit for both. Both Read(X) operations do not conflict; the only conflict is T1: Write(Y) before T2: Write(Y), yielding single edge $T_1 \rightarrow T_2$ (acyclic). Hence Schedule A is conflict-serializable (equivalent to serial order $T_1 \rightarrow T_2$).
- **Role of Locks:** Protocols like 2PL restrict lock acquisition/release so conflicting operations are serialized along transaction lock points, guaranteeing acyclic precedence graphs.

**📝 Example PQP Question (Jun 2026 Q4(a)):**

Differentiate between serial schedule and serializable schedule. How can it be assured that a schedule is serializable or not? Describe the role of locks in assuring serializability. (8 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Serial vs. Serializable Schedule:** A serial schedule runs transactions strictly one after another with zero interleaving. A serializable schedule interleaves operations concurrently yet produces the exact same final state as some serial schedule.
- **Testing Serializability (Precedence Graph):** Create a node for each transaction $T_i$. Add directed edge $T_i \rightarrow T_j$ whenever $T_i$ executes a conflicting operation (R-W, W-R, or W-W on the same item $X$) before $T_j$. The schedule is conflict-serializable iff the graph has no cycles.
- **Solution for Dec 2023 Q1(b) Schedule A:** $T_1$ executes Read(X), $T_2$ executes Read(X), $T_1$ executes Write(Y), $T_2$ executes Write(Y), followed by Commit for both. Both Read(X) operations do not conflict; the only conflict is T1: Write(Y) before T2: Write(Y), yielding single edge $T_1 \rightarrow T_2$ (acyclic). Hence Schedule A is conflict-serializable (equivalent to serial order $T_1 \rightarrow T_2$).
- **Role of Locks:** Protocols like 2PL restrict lock acquisition/release so conflicting operations are serialized along transaction lock points, guaranteeing acyclic precedence graphs.

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q4(a)(i))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Dec 2023 (Q1(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Jun 2024 (Q5(iii))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Jun 2026 (Q4(a))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q019: Explain deadlock in DBMS and deadlock prevention schemes such as Wound-Wait :id=q019

🟡 **Medium Priority** • **2x (9 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Deadlock Definition:** A circular wait state where two or more transactions hold locks and wait indefinitely for locks held by each other (e.g., $T_1$ holds $X$ and waits for $Y$, while $T_2$ holds $Y$ and waits for $X$).
- **Wound-Wait Scheme (Preemptive Timestamp Prevention):** Assigns each transaction $T_i$ a unique startup timestamp $TS(T_i)$ (smaller timestamp = older transaction). If older $T_i$ requests a lock held by younger $T_j$ ($TS(T_i) < TS(T_j)$), $T_i$ wounds (aborts/rolls back) $T_j$ and takes the lock; if younger $T_i$ requests a lock held by older $T_j$ ($TS(T_i) > TS(T_j)$), $T_i$ waits for $T_j$ to finish.
- **Starvation Avoidance:** Rolled-back younger transactions retain their original timestamp on restart so they eventually become oldest and commit.

**📝 Example PQP Question (Jun 2026 Q5(a)):**

Write short notes on following : (a) Wound-wait scheme for Deadlocks (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Deadlock Definition:** A circular wait state where two or more transactions hold locks and wait indefinitely for locks held by each other (e.g., $T_1$ holds $X$ and waits for $Y$, while $T_2$ holds $Y$ and waits for $X$).
- **Wound-Wait Scheme (Preemptive Timestamp Prevention):** Assigns each transaction $T_i$ a unique startup timestamp $TS(T_i)$ (smaller timestamp = older transaction). If older $T_i$ requests a lock held by younger $T_j$ ($TS(T_i) < TS(T_j)$), $T_i$ wounds (aborts/rolls back) $T_j$ and takes the lock; if younger $T_i$ requests a lock held by older $T_j$ ($TS(T_i) > TS(T_j)$), $T_i$ waits for $T_j$ to finish.
- **Starvation Avoidance:** Rolled-back younger transactions retain their original timestamp on restart so they eventually become oldest and commit.

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q5(d))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Jun 2026 (Q5(a))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q020: Construct serializable and lost-update execution schedules for given concurrent transactions TA, TB, and TC :id=q020

🟡 **Medium Priority** • **1x (10 marks)** • *Numerical*

**💡 Concept in Simple Words:**

- **Given Transactions:** $T_A$ (READ A; A=A+100; WRITE A), $T_B$ (READ B; B=B-100; WRITE B), $T_C$ (READ A; A=A+200; WRITE A). Assume initial A = 500, B = 500.Part (i) Serializable Schedule (TA → TC → TB): $T_B$ operates solely on B (disjoint from $T_A$ and $T_C$), while all operations of $T_A$ on A must precede $T_C$'s READ A: execute T_A: READ A → T_B: READ B → T_A: A = A + 100 → T_A: WRITE A → T_C: READ A → T_B: B = B - 100 → T_C: A = A + 200 → T_B: WRITE B → T_C: WRITE A. Final values: A = 800, B = 400.
- **Part (ii) Lost Update Schedule:** Interleave $T_A$ and $T_C$ so both read A = 500 before either writes: execute T_A: READ A (500) → T_C: READ A (500) → T_A: A = 600 → T_A: WRITE A (600) → T_C: A = 700 → T_C: WRITE A (700) (plus $T_B$'s ops). $T_A$'s +100 update is lost (A = 700 instead of 800).

**📝 Example PQP Question (Jun 2025 Q1(c)):**

Consider the following three transactions : (5+5=10 marks)TA​TB​TC​READ AREAD BREAD AA = A + 100B = B - 100A = A + 200WRITE AWRITE BWRITE AAssume that the three transactions $T_A$, $T_B$ and $T_C$ are executed concurrently. Show the execution schedules of these transactions for the following:
(i) The schedule is serializable with transaction sequence $T_A$, $T_C$ and $T_B$
(ii) The schedule which results in lost update problem.

<div class="q-example-answer">

**✅ Answer:**

- **Given Transactions:** $T_A$ (READ A; A=A+100; WRITE A), $T_B$ (READ B; B=B-100; WRITE B), $T_C$ (READ A; A=A+200; WRITE A). Assume initial A = 500, B = 500.Part (i) Serializable Schedule (TA → TC → TB): $T_B$ operates solely on B (disjoint from $T_A$ and $T_C$), while all operations of $T_A$ on A must precede $T_C$'s READ A: execute T_A: READ A → T_B: READ B → T_A: A = A + 100 → T_A: WRITE A → T_C: READ A → T_B: B = B - 100 → T_C: A = A + 200 → T_B: WRITE B → T_C: WRITE A. Final values: A = 800, B = 400.
- **Part (ii) Lost Update Schedule:** Interleave $T_A$ and $T_C$ so both read A = 500 before either writes: execute T_A: READ A (500) → T_C: READ A (500) → T_A: A = 600 → T_A: WRITE A (600) → T_C: A = 700 → T_C: WRITE A (700) (plus $T_B$'s ops). $T_A$'s +100 update is lost (A = 700 instead of 800).

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q1(c))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q021: Explain the execution states of a transaction with a diagram, and define lost update and unrepeatable read problems with examples :id=q021

🟡 **Medium Priority** • **1x (10 marks)** • *Diagram / Long Answer*

**💡 Concept in Simple Words:**

- **Active State:** Initial state while executing read/write statements.
- **Partially Committed State:** Reached after the final statement executes, before changes are flushed to disk.
- **Committed State:** All changes are permanently recorded on stable storage (transitions from Partially Committed).
- **Failed State:** Reached from Active or Partially Committed when normal execution cannot proceed due to an error or crash.
- **Aborted (Terminated) State:** Transaction is rolled back to its pre-transaction state via undo logs and either restarted or killed.
- **Lost Update & Unrepeatable Read:** In a lost update, two concurrent transactions read the same initial value and the second write overwrites the first; in an unrepeatable read, a transaction reads item $X$ twice and gets two different values because another concurrent transaction updated and committed $X$ in between.

**📝 Example PQP Question (Dec 2024 Q4(a)):**

Explain the states of a transaction execution with the help of a diagram. Also define the lost update and unrepeatable reads problems of concurrent execution of transactions with the help of an example of each. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Active State:** Initial state while executing read/write statements.
- **Partially Committed State:** Reached after the final statement executes, before changes are flushed to disk.
- **Committed State:** All changes are permanently recorded on stable storage (transitions from Partially Committed).
- **Failed State:** Reached from Active or Partially Committed when normal execution cannot proceed due to an error or crash.
- **Aborted (Terminated) State:** Transaction is rolled back to its pre-transaction state via undo logs and either restarted or killed.
- **Lost Update & Unrepeatable Read:** In a lost update, two concurrent transactions read the same initial value and the second write overwrites the first; in an unrepeatable read, a transaction reads item $X$ twice and gets two different values because another concurrent transaction updated and committed $X$ in between.

</div>

> **🗓️ Asked In Papers:** [Dec 2024 (Q4(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q022: Briefly discuss the optimistic concurrency control technique :id=q022

⚪ **Low Priority** • **1x (4 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Core Idea (Validation-Based / Lock-Free):** Assumes conflicts are rare, so transactions execute without acquiring locks using private local workspaces.
- **Three Execution Phases:**Read Phase: Transaction reads database items and performs all writes on temporary local variables.
- **Validation Phase:** Before committing, checks timestamp ordering against concurrent transactions ($ReadSet(T_j) \cap WriteSet(T_i) = \emptyset$ and $WriteSet(T_j) \cap WriteSet(T_i) = \emptyset$) to ensure serializability.
- **Write Phase:** If validation succeeds, local updates are applied to the database; if it fails, $T_j$ is aborted and restarted.
- **Best Use Case:** Read-heavy workloads with low contention (avoids locking overhead and deadlocks).

**📝 Example PQP Question (Jun 2026 Q4(c)):**

Briefly discuss optimistic concurrency control technique. (4 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Core Idea (Validation-Based / Lock-Free):** Assumes conflicts are rare, so transactions execute without acquiring locks using private local workspaces.
- **Three Execution Phases:**Read Phase: Transaction reads database items and performs all writes on temporary local variables.
- **Validation Phase:** Before committing, checks timestamp ordering against concurrent transactions ($ReadSet(T_j) \cap WriteSet(T_i) = \emptyset$ and $WriteSet(T_j) \cap WriteSet(T_i) = \emptyset$) to ensure serializability.
- **Write Phase:** If validation succeeds, local updates are applied to the database; if it fails, $T_j$ is aborted and restarted.
- **Best Use Case:** Read-heavy workloads with low contention (avoids locking overhead and deadlocks).

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q4(c))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q023: Define a transaction in DBMS with an example :id=q023

⚪ **Low Priority** • **1x (2 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Definition:** An indivisible, atomic sequence of database read and write operations forming a single logical unit of work that must either complete entirely (COMMIT) or leave the database unchanged (ROLLBACK).
- **Example:** ATM cash withdrawal: Read(Bal); Bal = Bal - 1000; Write(Bal); DispenseCash(); Commit;.

**📝 Example PQP Question (Dec 2022 Q1(c)(i)):**

Explain the following terms in the context of DBMS, with the help of an example for each : (i) Transaction (2 marks out of 10)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** An indivisible, atomic sequence of database read and write operations forming a single logical unit of work that must either complete entirely (COMMIT) or leave the database unchanged (ROLLBACK).
- **Example:** ATM cash withdrawal: Read(Bal); Bal = Bal - 1000; Write(Bal); DispenseCash(); Commit;.

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q1(c)(i))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore')
