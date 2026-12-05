# 📝 Short Notes & Differentiate Questions (MCS-207: Database Management Systems)

> **Exam Focus:** Across all **10 IGNOU TEE papers (Dec 2021 – June 2026)**, **Short Notes (`Q5`)** and **5-mark `Q1` Sweep questions (Modern Breadth Era: Dec 2025 – Jun 2026)** make up 40–60% of the paper. This guide ranks the **top 25 highest-frequency Short Notes, Differentiate, and 5-mark Theory questions** strictly by historical frequency, pairing each with a **Concept in Simple Words** intuition and an **exam-ready answer**.

---

## 📊 Quick Priority Index (Ranked by Frequency)

| Rank | Q-ID | Question / Topic | Type | Frequency | Priority |
| :---: | :---: | :--- | :---: | :---: | :---: |
| **1** | [**Q015**](/bca_new/mcs207/short-notes?id=q015) | Transaction Definition & ACID Properties | Short / Long Note | **8x** (53m) | 🔴 Very High |
| **2** | [**Q016**](/bca_new/mcs207/short-notes?id=q016) | Locking, Lock Types & Two-Phase Locking (2PL) | Theory / Diagram | **6x** (33m) | 🔴 Very High |
| **3** | [**Q063**](/bca_new/mcs207/short-notes?id=q063) | Log-Based Database Recovery (WAL, Undo/Redo) | Short / Long Note | **5x** (34m) | 🔴 Very High |
| **4** | [**Q080**](/bca_new/mcs207/short-notes?id=q080) | Relational Algebra Operations ($\sigma, \pi, \times, \cup, \bowtie$) | Theory + Examples | **5x** (34m) | 🔴 Very High |
| **5** | [**Q001**](/bca_new/mcs207/short-notes?id=q001) | Multi-Valued Dependency (MVD) vs. FD & 4NF | Differentiate + Note | **5x** (30m) | 🔴 Very High |
| **6** | [**Q017**](/bca_new/mcs207/short-notes?id=q017) | Concurrent Execution Anomalies (Lost Update, Dirty Read, Unrepeatable Read) | Theory | **4x** (39m) | 🔴 Very High |
| **7** | [**Q050**](/bca_new/mcs207/short-notes?id=q050) | RDBMS vs. Object-Oriented DBMS (OODBMS) | Differentiate | **4x** (23m) | 🔴 Very High |
| **8** | [**Q071**](/bca_new/mcs207/short-notes?id=q071) | Three-Level ANSI-SPARC Architecture & Data Independence | Diagram + Note | **4x** (22m) | 🔴 Very High |
| **9** | [**Q087**](/bca_new/mcs207/short-notes?id=q087) | Primary Index vs. Secondary Index | Differentiate | **4x** (19m) | 🔴 Very High |
| **10** | [**Q037**](/bca_new/mcs207/short-notes?id=q037) | Data Warehousing & Key Characteristics | Short Note | **4x** (16.5m) | 🔴 Very High |
| **11** | [**Q038**](/bca_new/mcs207/short-notes?id=q038) | Classification in Data Mining | Short Note | **4x** (15m) | 🔴 Very High |
| **12** | [**Q064**](/bca_new/mcs207/short-notes?id=q064) | Checkpoints in Database Recovery | Short Note | **4x** (15m) | 🔴 Very High |
| **13** | [**Q051**](/bca_new/mcs207/short-notes?id=q051) | Complex Data Types in ORDBMS / OODBMS | Short Note | **4x** (11.5m) | 🔴 Very High |
| **14** | [**Q003**](/bca_new/mcs207/short-notes?id=q003) | Desirable Properties of Decomposition (Lossless Join & Dependency Preservation) | Theory | **3x** (18m) | 🟠 High |
| **15** | [**Q072**](/bca_new/mcs207/short-notes?id=q072) | Traditional File-Based System vs. DBMS Approach | Differentiate | **3x** (16m) | 🟠 High |
| **16** | [**Q081**](/bca_new/mcs207/short-notes?id=q081) | Super Key, Candidate Key & Primary Key | Short Note | **3x** (16m) | 🟠 High |
| **17** | [**Q065**](/bca_new/mcs207/short-notes?id=q065) | Backward Recovery vs. Forward Recovery | Differentiate | **3x** (15m) | 🟠 High |
| **18** | [**Q082**](/bca_new/mcs207/short-notes?id=q082) | Entity Integrity & Referential Integrity | Short Note | **3x** (15m) | 🟠 High |
| **19** | [**Q094**](/bca_new/mcs207/short-notes?id=q094) | Steps in Query Processing | Short Note | **3x** (14m) | 🟠 High |
| **20** | [**Q004**](/bca_new/mcs207/short-notes?id=q004) | Insertion, Deletion & Update Anomalies | Short Note | **3x** (13m) | 🟠 High |
| **21** | [**Q025**](/bca_new/mcs207/short-notes?id=q025) | Weak Entity vs. Strong Entity | Differentiate + Note | **3x** (13m) | 🟠 High |
| **22** | [**Q039**](/bca_new/mcs207/short-notes?id=q039) | Data Mining vs. Knowledge Discovery (KDD) | Differentiate + Note | **3x** (13m) | 🟠 High |
| **23** | [**Q042**](/bca_new/mcs207/short-notes?id=q042) | Star Schema vs. Snowflake Schema | Differentiate + Note | **2x** (10m) | 🟡 Medium |
| **24** | [**Q053**](/bca_new/mcs207/short-notes?id=q053) | NoSQL Databases vs. RDBMS | Differentiate + Note | **2x** (9m) | 🟡 Medium |
| **25** | [**Q069**](/bca_new/mcs207/short-notes?id=q069) | Database Security vs. Data Integrity | Differentiate | **2x** (7m) | 🟡 Medium |

---

## 🔴 Tier 1: Very High Frequency (Asked 4–8 Times)

### Q015: #1 — Transaction Definition & ACID Properties :id=q015

🔴 **Very High Priority** • **8x (53 marks)** • *Short / Long Note*

**💡 Concept in Simple Words:**

Imagine transferring ₹5,000 from Account A to Account B. Either **both** the debit from A and credit to B succeed, or **neither** happens (you should never lose ₹5,000 mid-crash). A **Transaction** wraps those steps into one indivisible unit, and **ACID** is the 4-part guarantee keeping the bank's books safe.

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Transaction:** A logical unit of database work consisting of one or more `Read`/`Write` operations that transforms the database from one consistent state to another.
* **ACID Properties:**
  1. **Atomicity (All-or-Nothing):** Either all operations of the transaction commit, or all are rolled back on failure.
  2. **Consistency:** A transaction preserves all database integrity constraints (e.g., total sum `A + B` remains unchanged before and after a transfer).
  3. **Isolation:** Concurrent transactions execute without seeing each other's uncommitted intermediate states.
  4. **Durability:** Once a transaction commits, its changes survive system crashes via non-volatile logs.
* **Concurrent Execution:** Transactions are concurrent when their operations interleave in time on shared data items before either finishes.

</details>

---

### Q016: #2 — Locking, Lock Types & Two-Phase Locking (2PL) :id=q016

🔴 **Very High Priority** • **6x (33 marks)** • *Theory / Diagram*

**💡 Concept in Simple Words:**

Think of a lock as a restroom door latch: multiple people can look at a notice board at once (**Shared / Read Lock**), but only one person can edit a record at a time (**Exclusive / Write Lock**). **Two-Phase Locking (2PL)** says: grab all the locks you need first (**Growing Phase**), and once you release even one lock, you cannot ask for any new locks (**Shrinking Phase**).

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Lock Types:**
  * **Shared Lock (`S-Lock`):** Allows multiple transactions to read a data item concurrently, but blocks writes.
  * **Exclusive Lock (`X-Lock`):** Grants a single transaction both read and write access; blocks all other `S` and `X` locks.
* **Two-Phase Locking (2PL) Protocol:** Guarantees **conflict serializability** by dividing every transaction into two phases:
  1. **Growing Phase:** Transaction acquires locks (`S` or `X`) and releases none.
  2. **Shrinking Phase:** Transaction releases locks and cannot acquire any new locks.
* **Strict 2PL:** Holds all exclusive (`X`) locks until the transaction commits or aborts, preventing **cascading rollbacks** and dirty reads.

</details>

---

### Q063: #3 — Log-Based Database Recovery :id=q063

🔴 **Very High Priority** • **5x (34 marks)** • *Theory*

**💡 Concept in Simple Words:**

Before the DBMS changes any data on disk, it writes a diary entry in a **Transaction Log** (*Write-Ahead Logging*): "Transaction T1 started; T1 changed Balance from 1000 to 500; T1 committed." If power fails mid-way, the DBMS reads the diary to **Undo** unfinished transactions and **Redo** committed ones.

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Purpose of Log File:** An append-only sequential record on stable storage tracking every database modification (`<Ti, start>`, `<Ti, X, V_old, V_new>`, `<Ti, commit>`, `<Ti, abort>`).
* **Write-Ahead Logging (WAL) Rule:** Log records must be flushed to stable storage **before** the corresponding modified data pages are written to disk.
* **Recovery Strategies:**
  * **Deferred Modification (No-Undo / Redo):** Updates are buffered until `<Ti, commit>` is logged; on crash, uncommitted transactions need no undo, and committed ones are redone.
  * **Immediate Modification (Undo / Redo):** Updates may reach disk before commit; on crash, uncommitted transactions are **Undone** (restoring `V_old`) and committed transactions are **Redone** (applying `V_new`).

</details>

---

### Q080: #4 — Relational Algebra Operations :id=q080

🔴 **Very High Priority** • **5x (34 marks)** • *Theory + Examples*

**💡 Concept in Simple Words:**

Relational Algebra is the mathematical query language behind SQL: **Selection ($\sigma$)** filters *rows*, **Projection ($\pi$)** picks *columns*, **Cartesian Product ($\times$)** pairs every row of Table A with every row of Table B, and **Join ($\bowtie$)** pairs only matching rows.

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Selection ($\sigma_{\text{cond}}(R)$):** Unary operator returning rows of $R$ satisfying a predicate (e.g., $\sigma_{\text{Dept='CS'}}(\text{Student})$).
* **Projection ($\pi_{\text{cols}}(R)$):** Unary operator extracting specified columns and removing duplicate tuples (e.g., $\pi_{\text{Name, RollNo}}(\text{Student})$).
* **Cartesian Product ($R \times S$):** Binary operator combining every tuple of $R$ ($n_1$ rows) with every tuple of $S$ ($n_2$ rows), producing $n_1 \times n_2$ tuples.
* **Natural Join ($R \bowtie S$):** Combines tuples from $R$ and $S$ that match on all common attributes, eliminating duplicate join columns.
* **Set Operators ($R \cup S$, $R - S$):** Require **union compatibility** (same degree and matching attribute domains).

</details>

---

### Q001: #5 — Multi-Valued Dependency (MVD) vs. FD & 4NF :id=q001

🔴 **Very High Priority** • **5x (30 marks)** • *Differentiate + Note*

**💡 Concept in Simple Words:**

In `Employee(Emp_ID, Skill, Language)`, one employee can have *multiple* skills (`Java`, `SQL`) and *multiple* languages (`English`, `Hindi`) independently. Storing them in one table forces every Skill × Language combination. There is no single-value Functional Dependency here, yet redundancy explodes—that's a **Multi-Valued Dependency (MVD)**, solved by **4NF**.

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Multi-Valued Dependency ($X \twoheadrightarrow Y$):** In $R(X, Y, Z)$, $X$ multi-determines $Y$ if for each $X$, the set of $Y$ values is independent of $Z$.
* **MVD vs. FD:** An FD $X \rightarrow Y$ maps each $X$ to **at most one** $Y$ value; an MVD $X \twoheadrightarrow Y$ maps each $X$ to an **independent set** of $Y$ values. Every FD is a special case of MVD, not vice versa.
* **Fourth Normal Form (4NF):** $R$ is in 4NF iff it is in BCNF and for every non-trivial MVD $X \twoheadrightarrow Y$, $X$ is a superkey.
* **4NF Decomposition:** Split `Employee(Emp_ID, Skill, Language)` into `Emp_Skill(Emp_ID, Skill)` and `Emp_Lang(Emp_ID, Language)`.

</details>

---

### Q017: #6 — Concurrent Transaction Execution Anomalies :id=q017

🔴 **Very High Priority** • **4x (39 marks)** • *Theory*

**💡 Concept in Simple Words:**

When two transactions run at the same time without locks, three classic bugs happen: (1) **Lost Update** (both read 100 and overwrite each other's edit), (2) **Dirty Read** (T2 reads T1's uncommitted edit before T1 rolls back), and (3) **Unrepeatable Read** (T1 reads a row twice and sees a different value the second time because T2 modified it in between).

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

1. **Lost Update Anomaly:** Two transactions $T_1$ and $T_2$ read the same item $X$ and both update it based on the old value; the second write overwrites the first update (e.g., two concurrent deposits on the same balance).
2. **Dirty Read (Uncommitted Dependency):** $T_2$ reads a data item modified by $T_1$ before $T_1$ commits; if $T_1$ later aborts, $T_2$ has used invalid ("dirty") data.
3. **Unrepeatable (Inconsistent) Read:** $T_1$ reads $X$ twice and gets different values because $T_2$ updated and committed $X$ between $T_1$'s two reads.

</details>

---

### Q050: #7 — RDBMS vs. Object-Oriented DBMS (OODBMS) :id=q050

🔴 **Very High Priority** • **4x (23 marks)** • *Differentiate*

**💡 Concept in Simple Words:**

An **RDBMS** stores flat rows and columns and connects them with foreign-key joins, whereas an **OODBMS** stores full programming objects (data + methods + inheritance) directly with unique Object IDs (`OID`).

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

| Dimension | RDBMS | OODBMS |
| :--- | :--- | :--- |
| **Data Model** | Flat 2D tables (relations) with atomic values. | Objects encapsulating attributes + methods. |
| **Identity** | Value-based Primary Keys. | System-generated immutable `OID`. |
| **Inheritance** | Not natively supported. | Supports class hierarchies & polymorphism. |
| **Query Language** | Declarative SQL. | OQL / ODL or host-language navigation. |

</details>

---

### Q071: #8 — Three-Level ANSI-SPARC Architecture & Data Independence :id=q071

🔴 **Very High Priority** • **4x (22 marks)** • *Diagram + Note*

**💡 Concept in Simple Words:**

A DBMS separates **how users view data** (External), **what data and relationships exist** (Conceptual), and **how bytes are stored on disk** (Internal). That separation lets you change disk storage or add columns without breaking existing applications (**Data Independence**).

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Three Levels:**
  1. **External Level (View Level):** Customized user/application views hiding irrelevant tables.
  2. **Conceptual Level (Logical Level):** Community-wide schema defining all entities, attributes, relationships, and constraints.
  3. **Internal Level (Physical Level):** Low-level storage structures, B-tree indexes, and file organization on disk.
* **Data Independence:**
  * **Physical Data Independence:** Changing internal storage/indexes without altering the conceptual schema or external views.
  * **Logical Data Independence:** Modifying the conceptual schema (adding columns/tables) without rewriting external application views.

</details>

---

### Q087: #9 — Primary Index vs. Secondary Index :id=q087

🔴 **Very High Priority** • **4x (19 marks)** • *Differentiate*

**💡 Concept in Simple Words:**

A **Primary Index** is like a dictionary's thumb-tabs: the pages are already sorted alphabetically, so you only need one tab per page (**Sparse**). A **Secondary Index** is like the index at the back of a textbook: topics are scattered across pages, so you must list *every* occurrence (**Dense**).

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Primary Index:** Built on the physical ordering key field; **sparse** (one entry per data block); at most one per file; smaller and faster for range/sequential scans.
* **Secondary Index:** Built on a non-ordering field; **dense** (one entry per record); multiple allowed per file; higher storage and maintenance cost.
* **Why Primary Index is Advantageous:** Requires far fewer index blocks (fewer disk I/Os) and keeps matching range records physically clustered together.

</details>

---

### Q037: #10 — Data Warehousing & Key Characteristics :id=q037

🔴 **Very High Priority** • **4x (16.5 marks)** • *Short Note*

**💡 Concept in Simple Words:**

Your daily banking app (OLTP) only cares about today's balance. A **Data Warehouse** (OLAP) pulls years of historical data from many branches, cleans it, and stores it read-only so executives can spot long-term trends.

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Definition (Inmon):** A **subject-oriented, integrated, time-variant, and non-volatile** collection of data in support of management's decision-making process.
* **Four Key Characteristics:**
  1. **Subject-Oriented:** Organized around major subjects (Sales, Customers) rather than daily applications.
  2. **Integrated:** Consistent naming, units, and encoding across heterogeneous sources.
  3. **Time-Variant:** Stores historical snapshots (5–10+ years) tagged with time.
  4. **Non-Volatile:** Data is loaded via ETL and queried read-only (no routine row-level updates/deletes).

</details>

---

### Q038: #11 — Classification in Data Mining :id=q038

🔴 **Very High Priority** • **4x (15 marks)** • *Short Note*

**💡 Concept in Simple Words:**

**Classification** is supervised learning: you show the model past examples with known labels (e.g., "Approved" vs. "Defaulted" loans) so it learns rules to label new applicants automatically.

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Definition:** A **supervised** data mining task that maps input records to predefined discrete class labels using a model trained on labeled historical data.
* **Two-Step Process:** (1) **Training:** Build a classifier (Decision Tree, Naive Bayes, Neural Network) from training tuples with known classes; (2) **Prediction:** Evaluate accuracy on test data and classify unseen records.
* **Example:** Categorizing bank loan applicants as `Low Risk` or `High Risk` based on income, credit score, and age.

</details>

---

### Q064: #12 — Checkpoints in Database Recovery :id=q064

🔴 **Very High Priority** • **4x (15 marks)** • *Short Note*

**💡 Concept in Simple Words:**

Without a **Checkpoint**, crash recovery would have to scan the entire transaction log from day one! A checkpoint periodically flushes dirty pages to disk and writes a bookmark in the log so recovery only needs to scan from the last checkpoint.

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Definition:** A periodic synchronization point where the DBMS flushes all modified buffer pages and log records to stable disk and writes a `<checkpoint>` record to the log.
* **Role in Recovery:** Eliminates scanning the entire log history on crash—only transactions active at or started after the most recent `<checkpoint>` need Undo/Redo analysis, drastically reducing recovery time.

</details>

---

### Q051: #13 — Complex Data Types in ORDBMS / OODBMS :id=q051

🔴 **Very High Priority** • **4x (11.5 marks)** • *Short Note*

**💡 Concept in Simple Words:**

Classic SQL only lets a cell hold one atomic number or string. **ORDBMS** adds **complex data types**—arrays, sets, nested rows (`ROW`), and large media (`BLOB`/`CLOB`)—so rich objects fit directly in columns.

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Collection Types:** `ARRAY`, `SET`, `MULTISET`, and `LIST` allowing multi-valued attributes inside a single column.
* **Structured / Row Types (`ROW` / User-Defined Types):** Composite attributes grouping sub-fields (e.g., `Address(Street, City, Pin)`).
* **Large Objects & References:** `BLOB` (binary images/video), `CLOB` (large text), and `REF(type)` pointers using Object Identifiers (`OID`).

</details>

---

## 🟠 Tier 2: High-Frequency Short Notes & Comparisons (Asked 2–3 Times)

### Q003: #14 — Desirable Properties of Decomposition :id=q003
🟠 **High Priority** • **3x (18 marks)** • *Theory*

**💡 Concept in Simple Words:** Splitting one big table into smaller tables must never invent fake rows when joined back (**Lossless Join**) and should still let you check rules without expensive cross-table joins (**Dependency Preservation**).

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

1. **Attribute Preservation:** $\bigcup R_i = R$ (no attributes lost).
2. **Lossless-Join Property:** $R_1 \bowtie R_2 = R$ (no spurious tuples). Guaranteed if $(R_1 \cap R_2) \rightarrow R_1$ or $(R_1 \cap R_2) \rightarrow R_2$ in $F^+$.
3. **Dependency Preservation:** $(F_1 \cup F_2 \cup \dots \cup F_n)^+ = F^+$, allowing FDs to be enforced within individual tables without joins.

</details>

---

### Q072: #15 — Traditional File-Based System vs. DBMS :id=q072
🟠 **High Priority** • **3x (16 marks)** • *Differentiate*

**💡 Concept in Simple Words:** Separate Excel/text files per department duplicate data and break when formats change; a **DBMS** centralizes data with shared schemas, concurrency control, and crash recovery.

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

| Feature | File-Based System | DBMS Approach |
| :--- | :--- | :--- |
| **Redundancy** | High duplication across apps. | Controlled via normalization. |
| **Data Independence** | Tightly coupled to app code. | Logical & physical independence. |
| **Concurrency & Recovery** | Manual / none. | Built-in ACID, 2PL, and WAL logs. |
| **Security** | OS-level file permissions. | Role-based SQL privileges. |

</details>

---

### Q081: #16 — Super Key, Candidate Key & Primary Key :id=q081
🟠 **High Priority** • **3x (16 marks)** • *Short Note*

**💡 Concept in Simple Words:** A **Super Key** is any column set that uniquely identifies a row (even with extra columns); a **Candidate Key** is a minimal Super Key with no extra columns; the **Primary Key** is the one Candidate Key you pick as the table's main ID.

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Super Key:** Any attribute set $K$ that uniquely identifies every tuple in $R$ (e.g., `{RollNo, Name}`).
* **Candidate Key:** A **minimal** super key—removing any attribute destroys uniqueness (e.g., `{RollNo}` or `{Email}`).
* **Primary Key:** The chosen candidate key designated to uniquely identify tuples (`NOT NULL` + unique).
* **Composite Key:** A primary/candidate key consisting of two or more attributes (e.g., `(Student_ID, Course_Code)`).

</details>

---

### Q065: #17 — Backward Recovery vs. Forward Recovery :id=q065
🟠 **High Priority** • **3x (15 marks)** • *Differentiate*

**💡 Concept in Simple Words:** **Backward Recovery (Undo)** walks backward through the log to erase unfinished work after a crash; **Forward Recovery (Redo)** walks forward from a backup to replay committed work after disk failure.

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Backward Recovery (Undo):** Scans log backward from crash point to last checkpoint, restoring `V_old` for uncommitted transactions.
* **Forward Recovery (Redo):** Starts from last clean backup/checkpoint and scans log forward, re-applying `V_new` for committed transactions.

</details>

---

### Q082: #18 — Entity Integrity & Referential Integrity :id=q082
🟠 **High Priority** • **3x (15 marks)** • *Short Note*

**💡 Concept in Simple Words:** **Entity Integrity** says every row must have a non-null Primary Key; **Referential Integrity** says a Foreign Key cannot point to a non-existent parent row.

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Entity Integrity Constraint:** No attribute of a `PRIMARY KEY` may be `NULL`, ensuring every entity is uniquely identifiable.
* **Referential Integrity Constraint:** A `FOREIGN KEY` value in child table $R_1$ must either match an existing `PRIMARY KEY` value in parent table $R_2$ or be `NULL`.

</details>

---

### Q094: #19 — Steps in Query Processing :id=q094
🟠 **High Priority** • **3x (14 marks)** • *Short Note*

**💡 Concept in Simple Words:** When you run SQL, the DBMS (1) checks grammar & translates it to relational algebra, (2) picks the fastest execution plan, and (3) runs it on disk to return rows.

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

1. **Parsing and Translation:** Checks SQL syntax/semantics against the data dictionary and translates it into a relational algebra expression tree.
2. **Query Optimization:** Uses heuristic rules and catalog statistics to select the lowest-cost physical execution plan.
3. **Query Evaluation:** Executes the chosen plan via physical operators (scans, joins, sorting) to return result tuples.

</details>

---

### Q004: #20 — Insertion, Deletion & Update Anomalies :id=q004
🟠 **High Priority** • **3x (13 marks)** • *Short Note*

**💡 Concept in Simple Words:** Cramming Student + Course info into one table causes three headaches: you can't add a new course without a student (**Insertion**), deleting the last student erases the course (**Deletion**), and renaming a course requires updating dozens of rows (**Update**).

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Insertion Anomaly:** Cannot insert a valid entity because unrelated entity attributes are missing (e.g., a new course with no enrolled student).
* **Deletion Anomaly:** Deleting a record unintentionally erases facts about another entity (e.g., deleting the sole student in `CS101` loses `CS101` details).
* **Update Anomaly:** Updating a duplicated value requires modifying multiple rows; missing one causes inconsistency.

</details>

---

### Q025: #21 — Weak Entity vs. Strong Entity :id=q025
🟠 **High Priority** • **3x (13 marks)** • *Differentiate + Note*

**💡 Concept in Simple Words:** An `Employee` can exist on their own (**Strong Entity**), whereas a `Dependent` (child/spouse) only exists in the HR system through an `Employee` (**Weak Entity**).

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Strong Entity:** Has its own primary key and independent existence (single rectangle).
* **Weak Entity:** Lacks a full primary key; has a **partial key (discriminator)** and depends on an **identifying owner** with **total participation** (double rectangle + double diamond). Example: `Dependent(Dep_Name, Age)` identified by `Employee(Emp_ID)`.

</details>

---

### Q039: #22 — Data Mining vs. Knowledge Discovery (KDD) :id=q039
🟠 **High Priority** • **3x (13 marks)** • *Differentiate + Note*

**💡 Concept in Simple Words:** **KDD** is the whole kitchen-to-table recipe (cleaning, prepping, cooking, plating), while **Data Mining** is the actual cooking step where algorithms uncover hidden patterns.

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **KDD (Knowledge Discovery in Databases):** The complete multi-step process of Selection $\to$ Preprocessing/Cleaning $\to$ Transformation $\to$ **Data Mining** $\to$ Interpretation/Evaluation.
* **Data Mining:** The core algorithmic step within KDD that applies clustering, classification, or association-rule algorithms to extract patterns.

</details>

---

### Q042: #23 — Star Schema vs. Snowflake Schema :id=q042
🟡 **Medium Priority** • **2x (10 marks)** • *Differentiate + Note*

**💡 Concept in Simple Words:** Both put a central **Fact Table** in the middle; a **Star Schema** keeps surrounding dimension tables flat (fast queries), while a **Snowflake Schema** normalizes dimensions into sub-tables (saves space, more joins).

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Star Schema:** Central Fact Table linked to **denormalized** dimension tables; fewer joins and faster OLAP queries, at the cost of dimension redundancy.
* **Snowflake Schema:** Dimension tables are **normalized** into hierarchical sub-tables (e.g., `Product → Category → Department`); saves storage but requires more joins.

</details>

---

### Q053: #24 — NoSQL Databases vs. RDBMS :id=q053
🟡 **Medium Priority** • **2x (9 marks)** • *Differentiate + Note*

**💡 Concept in Simple Words:** **RDBMS** enforces strict tables and ACID rules (great for banking); **NoSQL** drops rigid schemas so you can store JSON documents or graphs and scale horizontally across many servers.

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **RDBMS:** Fixed tabular schema, SQL, vertical scaling, strict ACID transactions.
* **NoSQL:** Schema-less (Document, Key-Value, Column-Family, Graph), horizontal sharding, BASE/eventual consistency; ideal for high-volume unstructured/semi-structured web data.

</details>

---

### Q069: #25 — Database Security vs. Data Integrity :id=q069
🟡 **Medium Priority** • **2x (7 marks)** • *Differentiate*

**💡 Concept in Simple Words:** **Security** keeps *hackers and unauthorized users* out; **Integrity** stops *authorized users or bugs* from entering invalid data (like negative age or orphan orders).

<details class="q-example-box">
<summary class="q-example-label"><span>📝 Answer</span></summary>

* **Database Security:** Protects data against unauthorized access, disclosure, or malicious modification via authentication, DAC/MAC/RBAC, `GRANT`/`REVOKE`, and encryption.
* **Data Integrity:** Ensures accuracy, validity, and consistency of stored data via `PRIMARY KEY`, `FOREIGN KEY`, `CHECK`, `NOT NULL`, and ACID transactions.

</details>
