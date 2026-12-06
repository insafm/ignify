# 07. Database Recovery and Security

> **Syllabus Units:** Block 3 Unit 11 | **Rank:** #7 | **Frequency Score:** 102.0 marks | **Coverage:** 10/10 (100%) | **Importance:** High
> **Coverage:** 8 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q063: Explain log-based recovery techniques and the purpose of log files in database recovery with an example :id=q063

🔴 **Very High Priority** • **5x (34 marks)** • *Theory*

**💡 Concept in Simple Words:**

The **Transaction Log** acts like a flight black-box on disk: before modifying data, the DBMS records the old and new values so it can **Undo** unfinished work or **Redo** committed work after a crash.

**📝 Example PQP Question (Jun 2026 Q4(b)):**

What is recovery in databases? Briefly discuss. Explain log based recovery with suitable example. (8 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Log File:** An append-only sequential record on stable storage containing `<Ti, start>`, `<Ti, X, V_old, V_new>`, `<Ti, commit>`, and `<Ti, abort>`.
2. **Write-Ahead Logging (WAL):** Log records must be flushed to stable storage before the modified data page is written to disk.
3. **Recovery Methods:**
   - **Deferred Modification:** Delays all disk writes until `<Ti, commit>` is logged. On crash: uncommitted transactions are ignored (no Undo needed); committed ones are **Redone** using `V_new`.
   - **Immediate Modification:** Allows disk writes before commit. On crash: uncommitted transactions are **Undone** (restoring `V_old`), and committed transactions are **Redone** (applying `V_new`).

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q3(b))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2022 (Q4(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Dec 2024 (Q4(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Dec 2025 (Q1(f))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore'), [Jun 2026 (Q4(b))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q064: Explain checkpoints and their role in database recovery :id=q064

🟠 **High Priority** • **4x (15 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

A **Checkpoint** is a periodic 'save game' marker where dirty memory buffers are flushed to disk, so crash recovery only has to scan the log back to the last checkpoint instead of the beginning of time.

**📝 Example PQP Question (Jun 2026 Q5(b)):**

Write short notes on following : (b) Role of checkpoints in Recovery (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** A **Checkpoint** is a periodic synchronization point where the DBMS flushes all modified buffer pages and log records to disk and writes a `<checkpoint L>` record (listing active transactions `L`).
- **Role in Recovery:** Bounds how far backward the log must be scanned after a crash—transactions committed *before* the checkpoint need no Redo, drastically cutting recovery time.

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q1(c)(iii))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2023 (Q4(a)(iv))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Jun 2025 (Q5(e))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Jun 2026 (Q5(b))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q065: Explain and compare Backward Recovery and Forward Recovery with diagrams :id=q065

🟠 **High Priority** • **3x (15 marks)** • *Theory / Comparison*

**💡 Concept in Simple Words:**

**Backward Recovery (Undo)** walks backward through the log to erase uncommitted changes (`V_old`); **Forward Recovery (Redo)** walks forward from a backup/checkpoint to replay committed changes (`V_new`).

**📝 Example PQP Question (Jun 2025 Q4(c)):**

Explain the concept of backward recovery and forward recovery with the help of a diagram for each. (6 marks)

<div class="q-example-answer">

**✅ Answer:**

| Feature | Backward Recovery (UNDO) | Forward Recovery (REDO) |
| :--- | :--- | :--- |
| **Purpose** | Reverses updates of **uncommitted/aborted** transactions. | Reapplies updates of **committed** transactions lost in a crash. |
| **Log Value** | Uses **before-image (`V_old`)**. | Uses **after-image (`V_new`)**. |
| **Scan Direction** | Scans log **backward** from crash point to `<Ti, start>` / checkpoint. | Scans log **forward** from last checkpoint/backup to crash point. |

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q4(a)(iii))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Jun 2024 (Q4(b))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Jun 2025 (Q4(c))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q066: Explain database authorisation and READ, INSERT, and UPDATE privileges on data items :id=q066

🟡 **Medium Priority** • **2x (9 marks)** • *Theory*

**💡 Concept in Simple Words:**

A **Database Failure** can stem from a transaction abort, a sudden OS/power crash losing RAM buffers, or a physical disk crash—each requiring log Undo/Redo or media backups.

**📝 Example PQP Question (Dec 2025 Q4(b)):**

Explain the following authorisations on data items in a database system :
(i) READ
(ii) INSERT
(iii) UPDATE (6 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Transaction Failure:** Logical errors (division by zero, constraint violation) or system aborts (deadlock victim) $\to$ resolved by **Undo** rollback of that transaction.
2. **System Crash (Soft Failure):** Power loss or OS crash wiping volatile RAM buffers while disk remains intact $\to$ resolved by **Log-Based Undo/Redo** from the latest checkpoint.
3. **Media/Disk Failure (Hard Failure):** Physical disk head crash corrupting storage $\to$ resolved by restoring the latest **archival backup** and **Forward Recovery (Redo)** of committed log records.

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q4(a)(v))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Dec 2025 (Q4(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q067: Explain database security and the basic model of database access control :id=q067

🟡 **Medium Priority** • **2x (9 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

**Database Access Control** decides *who* can read or modify *what*—via Discretionary (`GRANT`/`REVOKE`), Mandatory (security clearances), or Role-Based (RBAC) policies.

**📝 Example PQP Question (Dec 2024 Q5(e)):**

Write short notes on any four of the following ; (e) Basic model of database access control (5 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Discretionary Access Control (DAC):** Owners grant/revoke privileges (`GRANT SELECT ON Emp TO U1`) to specific users.
2. **Mandatory Access Control (MAC):** System enforces strict security clearance levels (`Top Secret > Secret > Confidential`) via Bell-LaPadula rules (no read-up, no write-down).
3. **Role-Based Access Control (RBAC):** Privileges are assigned to **Roles** (`DBA`, `Clerk`), and users are assigned to roles—simplifying enterprise administration.

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q5(e))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2024 (Q5(e))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q068: Explain what Data Recovery is, why it is needed, and how it is performed with an example :id=q068

🟡 **Medium Priority** • **2x (8 marks)** • *Theory*

**💡 Concept in Simple Words:**

Recovery techniques ensure atomicity and durability across crashes using **Log-Based Recovery** (Deferred vs. Immediate modification) and **Shadow Paging**.

**📝 Example PQP Question (Dec 2021 Q4(a)):**

What is Data Recovery ? How can it be performed? Explain with the help of an example. (6 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Deferred Modification:** Buffers writes until commit; recovery requires only **Redo** (`V_new`).
- **Immediate Modification:** Writes to disk before commit; recovery requires **Undo** (`V_old`) for uncommitted and **Redo** (`V_new`) for committed transactions.
- **Shadow Paging:** Maintains two page tables—a **Shadow Page Table** (clean state on disk) and a **Current Page Table** (modified pages). On crash, simply discard the current table; on commit, atomically switch the root pointer to the current table.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q4(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Dec 2022 (Q1(c)(iv))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore')

---

### Q069: Differentiate between database security and data integrity and explain their relationship :id=q069

🟡 **Medium Priority** • **2x (8 marks)** • *Short Answer / Comparison*

**💡 Concept in Simple Words:**

**Database Security** keeps unauthorized users and hackers out (authentication, encryption, privileges), while **Data Integrity** stops valid users or bugs from storing invalid data (`PK`, `FK`, `CHECK`).

**📝 Example PQP Question (Jun 2026 Q5(c)):**

Write short notes on following : (c) Relationship between Database security and Integrity (5 marks)

<div class="q-example-answer">

**✅ Answer:**

| Feature | Database Security | Data Integrity |
| :--- | :--- | :--- |
| **Focus** | Protecting data from **unauthorized access, theft, or tampering**. | Ensuring stored data is **accurate, valid, and consistent**. |
| **Mechanisms** | Authentication, encryption, DAC/MAC/RBAC, `GRANT`/`REVOKE`. | `PRIMARY KEY`, `FOREIGN KEY`, `CHECK`, `NOT NULL`, ACID. |

</div>

> **🗓️ Asked In Papers:** [Dec 2023 (Q1(e))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Jun 2026 (Q5(c))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q070: Explain different kinds of failures that a transaction encounters during execution :id=q070

⚪ **Low Priority** • **1x (4 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

SQL **Privileges** (`SELECT`, `INSERT`, `UPDATE`, `DELETE`) are granted or revoked per user/role so every user gets only the minimum access needed for their job.

**📝 Example PQP Question (Dec 2023 Q1(d)):**

Explain different kinds of failures that a transaction program encounters during execution. (4 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Authorization Privileges in SQL:**
  - `SELECT` (`READ`): Permits reading tuples/columns from a table or view.
  - `INSERT`: Permits adding new rows.
  - `UPDATE`: Permits modifying existing attribute values.
  - `DELETE`: Permits removing rows.
- **SQL Example:**
```sql
GRANT SELECT, UPDATE (salary) ON Employee TO hr_user;
REVOKE DELETE ON Employee FROM hr_user;
```

</div>

> **🗓️ Asked In Papers:** [Dec 2023 (Q1(d))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore')
