# ⚖️ High-Frequency Database Comparisons (MCS-207)

> **Exam Relevance:** Direct comparative questions appear across `Q1`, `Q2–Q4`, and `Q5` in every MCS-207 TEE paper. Structured markdown comparison tables with 4–5 distinct criteria and concrete examples reliably score full marks.

---

## 🧭 Master Comparison Index (21 Repeated Pairs)

| Pair # | Comparison Subject | Primary Module | Key Distinction | Question Link |
| :---: | :--- | :--- | :--- | :---: |
| **01** | **Multi-Valued Dependency (MVD) vs. Functional Dependency (FD)** | [01. Normalization](/bca_new/mcs207/topics/01-normalization-functional-dependencies.md) | Set-valued independence ($X \twoheadrightarrow Y$) vs. single-value determinant ($X \rightarrow Y$) | [**Q001**](/bca_new/mcs207/topics/01-normalization-functional-dependencies?id=q001) |
| **02** | **RDBMS vs. Object-Oriented DBMS (OODBMS)** | [06. OODBMS & NoSQL](/bca_new/mcs207/topics/06-oodbms-nosql-emerging-databases.md) | Flat tables + SQL vs. objects + OID + inheritance | [**Q050**](/bca_new/mcs207/topics/06-oodbms-nosql-emerging-databases?id=q050) |
| **03** | **Primary Index vs. Secondary Index** | [10. File Org & Indexing](/bca_new/mcs207/topics/10-file-organization-indexing.md) | Ordered data file (sparse) vs. non-ordering key (dense) | [**Q087**](/bca_new/mcs207/topics/10-file-organization-indexing?id=q087) |
| **04** | **Serial Schedule vs. Serializable Schedule** | [02. Transactions & CC](/bca_new/mcs207/topics/02-transactions-concurrency-control.md) | Non-interleaved vs. interleaved equivalent to serial | [**Q018**](/bca_new/mcs207/topics/02-transactions-concurrency-control?id=q018) |
| **05** | **Backward Recovery vs. Forward Recovery** | [07. Recovery & Security](/bca_new/mcs207/topics/07-database-recovery-security.md) | Undo uncommitted writes vs. Redo committed writes | [**Q065**](/bca_new/mcs207/topics/07-database-recovery-security?id=q065) |
| **06** | **Traditional File-Based System vs. DBMS Approach** | [08. DBMS Architecture](/bca_new/mcs207/topics/08-dbms-architecture-fundamentals.md) | Application-coupled files vs. centralized schema & ACID | [**Q072**](/bca_new/mcs207/topics/08-dbms-architecture-fundamentals?id=q072) |
| **07** | **Data Mining vs. Data Warehousing** | [05. DW & Data Mining](/bca_new/mcs207/topics/05-data-warehousing-data-mining.md) | Pattern discovery vs. integrated historical repository | [**Q040**](/bca_new/mcs207/topics/05-data-warehousing-data-mining?id=q040) |
| **08** | **NoSQL Databases vs. RDBMS** | [06. OODBMS & NoSQL](/bca_new/mcs207/topics/06-oodbms-nosql-emerging-databases.md) | Schema-less horizontal scale vs. fixed schema & ACID | [**Q053**](/bca_new/mcs207/topics/06-oodbms-nosql-emerging-databases?id=q053) |
| **09** | **Database Security vs. Data Integrity** | [07. Recovery & Security](/bca_new/mcs207/topics/07-database-recovery-security.md) | Unauthorized access prevention vs. data correctness | [**Q069**](/bca_new/mcs207/topics/07-database-recovery-security?id=q069) |
| **10** | **Query Optimization vs. Query Evaluation** | [11. Query Processing](/bca_new/mcs207/topics/11-query-processing-optimization.md) | Choosing lowest-cost plan vs. executing the chosen plan | [**Q095**](/bca_new/mcs207/topics/11-query-processing-optimization?id=q095) |
| **11** | **Star Schema vs. Snowflake Schema** | [05. DW & Data Mining](/bca_new/mcs207/topics/05-data-warehousing-data-mining.md) | Denormalized dimensions vs. normalized sub-dimensions | [**Q042**](/bca_new/mcs207/topics/05-data-warehousing-data-mining?id=q042) |
| **12** | **Data Mining vs. Knowledge Discovery (KDD)** | [05. DW & Data Mining](/bca_new/mcs207/topics/05-data-warehousing-data-mining.md) | Core algorithm step vs. end-to-end discovery pipeline | [**Q039**](/bca_new/mcs207/topics/05-data-warehousing-data-mining?id=q039) |
| **13** | **Weak Entity vs. Strong Entity** | [03. ER & EER Modeling](/bca_new/mcs207/topics/03-er-eer-modeling.md) | Partial key + owner dependency vs. own primary key | [**Q025**](/bca_new/mcs207/topics/03-er-eer-modeling?id=q025) |
| **14** | **Classification vs. Clustering (Data Mining)** | [05. DW & Data Mining](/bca_new/mcs207/topics/05-data-warehousing-data-mining.md) | Supervised labeled classes vs. unsupervised grouping | [**Q046**](/bca_new/mcs207/topics/05-data-warehousing-data-mining?id=q046) |
| **15** | **Dimensional Table vs. Fact Table** | [05. DW & Data Mining](/bca_new/mcs207/topics/05-data-warehousing-data-mining.md) | Descriptive attributes vs. numeric measures & FKs | [**Q045**](/bca_new/mcs207/topics/05-data-warehousing-data-mining?id=q045) |
| **16** | **Operational Data vs. Data Warehouse Data** | [05. DW & Data Mining](/bca_new/mcs207/topics/05-data-warehousing-data-mining.md) | Current OLTP updates vs. historical OLAP read-only | [**Q047**](/bca_new/mcs207/topics/05-data-warehousing-data-mining?id=q047) |
| **17** | **DBMS vs. RDBMS** | [03. ER & EER Modeling](/bca_new/mcs207/topics/03-er-eer-modeling.md) | General file/navigational/relational vs. Codd's tables | [**Q027**](/bca_new/mcs207/topics/03-er-eer-modeling?id=q027) |
| **18** | **Views vs. Tables (SQL)** | [04. SQL & Advanced SQL](/bca_new/mcs207/topics/04-sql-advanced-sql.md) | Virtual stored query vs. physical stored base relation | [**Q033**](/bca_new/mcs207/topics/04-sql-advanced-sql?id=q033) |
| **19** | **Stored Procedures vs. Triggers** | [04. SQL & Advanced SQL](/bca_new/mcs207/topics/04-sql-advanced-sql.md) | Explicit `CALL`/invocation vs. event-driven auto-fire | [**Q036**](/bca_new/mcs207/topics/04-sql-advanced-sql?id=q036) |
| **20** | **Conceptual Data Models vs. Object-Based Models** | [08. DBMS Architecture](/bca_new/mcs207/topics/08-dbms-architecture-fundamentals.md) | High-level ER/semantic design vs. class/method/OID | [**Q077**](/bca_new/mcs207/topics/08-dbms-architecture-fundamentals?id=q077) |
| **21** | **Fixed-Length vs. Variable-Length Records (HDD/SSD)** | [10. File Org & Indexing](/bca_new/mcs207/topics/10-file-organization-indexing.md) | Uniform byte offset vs. slotted-page / delimiter overhead | [**Q091**](/bca_new/mcs207/topics/10-file-organization-indexing?id=q091) |

---

## 📝 Canonical Comparison Guides

### ⚖️ 1. Multi-Valued Dependency (MVD) vs. Functional Dependency (FD)
[**Q001**](/bca_new/mcs207/topics/01-normalization-functional-dependencies?id=q001) • **Asked 5 times (30 marks)** • *Recent: Dec 2025 Q2(c), Jun 2025 Q3(b), Dec 2024 Q3(b)*

| Parameter | Functional Dependency ($X \rightarrow Y$) | Multi-Valued Dependency ($X \twoheadrightarrow Y$) |
| :--- | :--- | :--- |
| **Cardinality Mapping** | Each $X$ maps to **at most one** value of $Y$. | Each $X$ maps to a **set of independent** values of $Y$. |
| **Dependency Type** | Equality-generating dependency. | Tuple-generating dependency. |
| **Normal Form Addressed** | Eliminated by 2NF, 3NF, and BCNF. | Persists in BCNF; eliminated by **4NF**. |
| **Example** | `Emp_ID → Emp_Name` | `Emp_ID ↠ Skill` and `Emp_ID ↠ Language` |

---

### ⚖️ 2. RDBMS vs. Object-Oriented DBMS (OODBMS)
[**Q050**](/bca_new/mcs207/topics/06-oodbms-nosql-emerging-databases?id=q050) • **Asked 4 times (23 marks)** • *Dec 2021 Q1(d), Jun 2022 Q3(c), Dec 2022 Q1(d)(i), Jun 2023 Q5(a)*

| Parameter | RDBMS | OODBMS |
| :--- | :--- | :--- |
| **Data Representation** | Flat 2D tables (relations) of atomic values. | Complex objects encapsulating state + behavior (methods). |
| **Object Identity** | Value-based Primary Keys (`PRIMARY KEY`). | System-generated immutable Object Identifier (`OID`). |
| **Schema & Inheritance** | No native class inheritance; uses foreign-key joins. | Supports class hierarchies, inheritance, and polymorphism. |
| **Query Language** | Standardized declarative SQL. | OQL / ODL (ODMG standard) or host-language navigation. |
| **Best Fit** | Structured business/OLTP data (banking, ERP). | CAD/CAM, multimedia, GIS, complex nested objects. |

---

### ⚖️ 3. Primary Index vs. Secondary Index
[**Q087**](/bca_new/mcs207/topics/10-file-organization-indexing?id=q087) • **Asked 4 times (19 marks)** • *Dec 2021 Q2(b), Jun 2022 Q5(c), Dec 2022 Q2(d), Jun 2026 Q3(b)(ii)*

| Parameter | Primary Index | Secondary Index |
| :--- | :--- | :--- |
| **Ordering Field** | Built on the **ordering key field** of the data file. | Built on a **non-ordering** (candidate or non-key) field. |
| **Density** | **Sparse** (one index entry per data block). | **Dense** (one index entry per record in the data file). |
| **Index Size & Levels** | Much smaller index; fewer disk I/O levels. | Larger index; more levels and higher maintenance overhead. |
| **Count per Table** | At most **one** per table (physical order). | **Multiple** allowed per table. |

---

### ⚖️ 4. Serial Schedule vs. Serializable Schedule
[**Q018**](/bca_new/mcs207/topics/02-transactions-concurrency-control?id=q018) • **Asked 4 times (21 marks)** • *Jun 2023 Q4(a)(i), Dec 2023 Q1(b), Jun 2024 Q5(iii), Jun 2026 Q4(a)*

| Parameter | Serial Schedule | Serializable Schedule |
| :--- | :--- | :--- |
| **Execution Mode** | Transactions run strictly **one after another** (no interleaving). | Operations of concurrent transactions **interleave** in time. |
| **Concurrency & Throughput** | Zero concurrency; poor CPU/I/O utilization. | High concurrency and throughput. |
| **Consistency Guarantee** | Always consistent (each transaction sees committed state). | Consistent because its effect equals **some serial schedule** (acyclic precedence graph). |

---

### ⚖️ 5. Backward Recovery vs. Forward Recovery
[**Q065**](/bca_new/mcs207/topics/07-database-recovery-security?id=q065) • **Asked 3 times (14 marks)** • *Jun 2023 Q4(a)(iii), Jun 2024 Q4(b), Jun 2025 Q4(c)*

| Parameter | Backward Recovery (Undo) | Forward Recovery (Redo) |
| :--- | :--- | :--- |
| **Log Direction** | Scans log **backward** from crash point to last checkpoint. | Scans log **forward** from last checkpoint (or backup). |
| **Action Taken** | Restores `V_old` for **uncommitted** transactions. | Re-applies `V_new` for **committed** transactions. |
| **Primary Use Case** | Rolling back aborted/incomplete transactions after system crash. | Recovering committed updates after media/disk failure using backup + log. |

---

### ⚖️ 6. Traditional File-Based System vs. DBMS Approach
[**Q072**](/bca_new/mcs207/topics/08-dbms-architecture-fundamentals?id=q072) • **Asked 3 times (15 marks)** • *Dec 2021 Q2(a), Jun 2024 Q1(a), Jun 2026 Q1(a)*

| Parameter | File-Based System | DBMS Approach |
| :--- | :--- | :--- |
| **Data Redundancy** | High duplication across isolated application files. | Controlled redundancy via centralized normalization. |
| **Data Independence** | Tightly coupled to application file formats. | Logical & physical data independence via 3-level schema. |
| **Concurrency & Recovery** | No built-in locking or crash recovery. | Built-in ACID transactions, 2PL, and WAL recovery. |
| **Security & Integrity** | OS-level file permissions only. | Fine-grained SQL privileges and integrity constraints. |

---

### ⚖️ 7. Data Mining vs. Data Warehousing (and vs. KDD)
[**Q040**](/bca_new/mcs207/topics/05-data-warehousing-data-mining?id=q040) / [**Q039**](/bca_new/mcs207/topics/05-data-warehousing-data-mining?id=q039)

| Parameter | Data Warehousing | Data Mining | KDD (Knowledge Discovery) |
| :--- | :--- | :--- | :--- |
| **Primary Role** | Subject-oriented, integrated, time-variant, non-volatile **storage** via ETL. | **Algorithmic step** extracting hidden patterns (classification, clustering, rules). | **End-to-end process** (selection, cleaning, transformation, mining, evaluation). |
| **Relationship** | Provides clean historical data input for mining. | Core analytical engine inside KDD. | Encompasses data warehousing + data mining + interpretation. |

---

### ⚖️ 8. NoSQL Databases vs. RDBMS
[**Q053**](/bca_new/mcs207/topics/06-oodbms-nosql-emerging-databases?id=q053) • **Asked 2 times (9 marks)** • *Dec 2021 Q5(c), Jun 2023 Q5(e)*

| Parameter | RDBMS | NoSQL Databases |
| :--- | :--- | :--- |
| **Schema** | Predefined, rigid relational schema. | Dynamic / schema-less (JSON documents, key-value, column-family, graph). |
| **Scaling Model** | Primarily vertical scaling (scale-up). | Horizontal scaling (sharding across commodity nodes). |
| **Consistency Model** | Strict **ACID** transactions. | Typically **BASE** / eventual consistency (tunable). |

---

### ⚖️ 9. Database Security vs. Data Integrity
[**Q069**](/bca_new/mcs207/topics/07-database-recovery-security?id=q069) • **Asked 2 times (7 marks)** • *Dec 2023 Q1(e), Jun 2026 Q5(c)*

| Parameter | Database Security | Data Integrity |
| :--- | :--- | :--- |
| **Objective** | Protects data from **unauthorized access, theft, or malicious alteration**. | Ensures data remains **accurate, consistent, and valid** over its lifecycle. |
| **Mechanisms** | Authentication, DAC/MAC/RBAC, `GRANT`/`REVOKE`, encryption. | `PRIMARY KEY`, `FOREIGN KEY`, `CHECK`, `NOT NULL`, ACID transactions. |

---

### ⚖️ 10. Query Optimization vs. Query Evaluation
[**Q095**](/bca_new/mcs207/topics/11-query-processing-optimization?id=q095) • **Asked 2 times (9 marks)** • *Dec 2021 Q4(b), Jun 2022 Q4(a)*

| Parameter | Query Optimization | Query Evaluation |
| :--- | :--- | :--- |
| **Goal** | Selects the **lowest-cost execution plan** among equivalent relational algebra trees. | **Executes** the chosen physical plan to produce the result tuples. |
| **Techniques** | Heuristic rewriting (pushing $\sigma, \pi$ below $\bowtie$) & cost-based catalog estimation. | Physical operator algorithms (linear/index scan, nested-loop, sort-merge, hash join). |

---

### ⚖️ 11. Star Schema vs. Snowflake Schema
[**Q042**](/bca_new/mcs207/topics/05-data-warehousing-data-mining?id=q042) • **Asked 2 times (10 marks)** • *Jun 2025 Q5(c), Dec 2025 Q1(g)*

| Parameter | Star Schema | Snowflake Schema |
| :--- | :--- | :--- |
| **Dimension Tables** | **Denormalized** single table per dimension. | **Normalized** into hierarchical sub-dimension tables. |
| **Query Performance** | Faster queries (fewer joins). | Slower queries (more multi-level joins). |
| **Storage Redundancy** | Higher storage due to repeated dimension attributes. | Lower storage redundancy. |

---

### ⚖️ 12. Weak Entity vs. Strong Entity
[**Q025**](/bca_new/mcs207/topics/03-er-eer-modeling?id=q025) • *Dec 2023 Q5(i)*

| Parameter | Strong Entity | Weak Entity |
| :--- | :--- | :--- |
| **Primary Key** | Has its own complete **Primary Key**. | Has only a **Partial Key (Discriminator)**; borrows owner's PK. |
| **Participation** | Independent existence; optional or total participation. | **Total participation** in identifying relationship; double-rectangle notation. |

---

### ⚖️ 13. Classification vs. Clustering (Data Mining)
[**Q046**](/bca_new/mcs207/topics/05-data-warehousing-data-mining?id=q046) • *Jun 2023 Q5(b)*

| Parameter | Classification | Clustering |
| :--- | :--- | :--- |
| **Learning Type** | **Supervised** learning using pre-labeled training data. | **Unsupervised** learning on unlabeled data. |
| **Output** | Assigns new records to predefined discrete classes (e.g., Loan: Approved/Rejected). | Discovers natural groups maximizing intra-cluster similarity (e.g., customer segments). |

---

### ⚖️ 14. Dimensional Table vs. Fact Table
[**Q045**](/bca_new/mcs207/topics/05-data-warehousing-data-mining?id=q045) • *Jun 2023 Q5(c)*

| Parameter | Fact Table | Dimension Table |
| :--- | :--- | :--- |
| **Contents** | Numeric **measures/metrics** (`Sales_Amt`, `Qty`) + Foreign Keys to dimensions. | Descriptive **textual attributes** (`Product_Name`, `Region`, `Quarter`). |
| **Row Volume** | Very large (millions/billions of event rows). | Much smaller (thousands of reference rows). |

---

### ⚖️ 15. Operational Data vs. Data Warehouse Data
[**Q047**](/bca_new/mcs207/topics/05-data-warehousing-data-mining?id=q047) • *Jun 2023 Q5(d)*

| Parameter | Operational Data (OLTP) | Data Warehouse Data (OLAP) |
| :--- | :--- | :--- |
| **Purpose** | Day-to-day transactions (insert, update, delete). | Historical decision support & analytical queries. |
| **Time Horizon** | Current / real-time snapshot. | Historical (5–10+ years, time-variant, non-volatile). |

---

### ⚖️ 16. DBMS vs. RDBMS
[**Q027**](/bca_new/mcs207/topics/03-er-eer-modeling?id=q027) • *Jun 2026 Q1(e)*

| Parameter | DBMS | RDBMS |
| :--- | :--- | :--- |
| **Storage Structure** | Files, hierarchical trees, or network pointers. | Normalized **tables (relations)** with rows and columns. |
| **Relationships & Integrity** | Application-managed links; limited Codd compliance. | Foreign keys, integrity constraints, and Codd's 12 rules. |

---

### ⚖️ 17. Views vs. Tables (SQL)
[**Q033**](/bca_new/mcs207/topics/04-sql-advanced-sql?id=q033) • *Jun 2026 Q3(a)*

| Parameter | Base Table | View (`CREATE VIEW`) |
| :--- | :--- | :--- |
| **Storage** | Physically stores data on disk. | **Virtual table** storing only the `SELECT` query definition. |
| **Updatability** | Directly supports `INSERT`/`UPDATE`/`DELETE`. | Read-only if it uses `GROUP BY`, aggregates, `DISTINCT`, or multi-table joins. |

---

### ⚖️ 18. Stored Procedures vs. Triggers
[**Q036**](/bca_new/mcs207/topics/04-sql-advanced-sql?id=q036) • *Jun 2026 Q3(b)(i)*

| Parameter | Stored Procedure | Trigger |
| :--- | :--- | :--- |
| **Invocation** | **Explicitly called** by user/application (`CALL proc()`). | **Automatically fired** by DML events (`BEFORE`/`AFTER INSERT/UPDATE/DELETE`). |
| **Parameters** | Accepts `IN`, `OUT`, `INOUT` parameters. | Takes **no explicit parameters**; uses `OLD`/`NEW` row references. |

---

### ⚖️ 19. Conceptual Data Models vs. Object-Based Models
[**Q077**](/bca_new/mcs207/topics/08-dbms-architecture-fundamentals?id=q077) • *Jun 2026 Q1(b)*

| Parameter | Conceptual Data Models | Object-Based Models |
| :--- | :--- | :--- |
| **Purpose** | High-level semantic design independent of any DBMS (e.g., **ER/EER**). | Implementation-ready modeling with **classes, methods, OIDs, inheritance** (OODBMS). |

---

### ⚖️ 20. Fixed-Length vs. Variable-Length Records (HDD/SSD)
[**Q091**](/bca_new/mcs207/topics/10-file-organization-indexing?id=q091) • *Jun 2026 Q1(f)*

| Parameter | Fixed-Length Records | Variable-Length Records |
| :--- | :--- | :--- |
| **Layout & Access** | Every record occupies exact $L$ bytes; direct offset $i \times L$. | Uses slotted-page directory / delimiters; variable byte offsets. |
| **Space vs. Overhead** | Simple free-list management, but wastes space on `VARCHAR`/nulls. | Compact storage, but causes fragmentation and relocation overhead on updates. |
