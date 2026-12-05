# 11. Query Processing and Optimization

> **Syllabus Units:** Block 3 Unit 12 | **Rank:** #11 | **Frequency Score:** 51.0 marks | **Coverage:** 8/10 (80%) | **Importance:** Low
> **Coverage:** 6 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q094: Explain query processing and list its basic steps :id=q094

🟠 **High Priority** • **3x (14 marks)** • *Theory*

**💡 Concept in Simple Words:**

- **Definition:** The end-to-end sequence of activities the DBMS performs to translate a high-level declarative SQL query into low-level physical data-access instructions and return results.
- **Parsing and Translation:** Checks syntax, verifies schema/attribute names via the Data Dictionary, and translates SQL into an internal Relational Algebra expression.
- **Optimization:** Generates equivalent algebraic execution plans, estimates I/O + CPU cost using table statistics, and selects the minimum-cost execution plan.
- **Evaluation:** Executes the chosen physical operators (scans, joins, sorts) via the Query Evaluation Engine to produce output tuples.

**📝 Example PQP Question (Jun 2024 Q1(c)):**

What is query processing? List the basic steps in query processing. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** The end-to-end sequence of activities the DBMS performs to translate a high-level declarative SQL query into low-level physical data-access instructions and return results.
- **Parsing and Translation:** Checks syntax, verifies schema/attribute names via the Data Dictionary, and translates SQL into an internal Relational Algebra expression.
- **Optimization:** Generates equivalent algebraic execution plans, estimates I/O + CPU cost using table statistics, and selects the minimum-cost execution plan.
- **Evaluation:** Executes the chosen physical operators (scans, joins, sorts) via the Query Evaluation Engine to produce output tuples.

</div>

> **🗓️ Asked In Papers:** [Dec 2023 (Q5(iv))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Jun 2024 (Q1(c))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Dec 2025 (Q4(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q095: Explain query optimization and how it differs from query evaluation :id=q095

🟡 **Medium Priority** • **2x (13 marks)** • *Theory / Comparison*

**💡 Concept in Simple Words:**

- **Query Optimization:** Choosing the cheapest physical execution plan among equivalent relational algebra trees using heuristic rules (push $\sigma$ and $\pi$ before $\bowtie$) and cost-based statistics (table sizes, index selectivity).DimensionQuery OptimizationQuery EvaluationGoalPlan selection — find the lowest-cost execution strategyPlan execution — run the selected physical plan to generate rowsTimingCompile-time / pre-execution planning phaseRuntime data-retrieval phaseTechniquesEquivalence rules, heuristic pushdown, cost estimationLinear/B-tree scan algorithms, hash/sort-merge joins

**📝 Example PQP Question (Jun 2022 Q4(a)):**

What is meant by the term "Query Optimisation" ? Explain with the help of an example. How is query optimisation different from query evaluation ? (7 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Query Optimization:** Choosing the cheapest physical execution plan among equivalent relational algebra trees using heuristic rules (push $\sigma$ and $\pi$ before $\bowtie$) and cost-based statistics (table sizes, index selectivity).DimensionQuery OptimizationQuery EvaluationGoalPlan selection — find the lowest-cost execution strategyPlan execution — run the selected physical plan to generate rowsTimingCompile-time / pre-execution planning phaseRuntime data-retrieval phaseTechniquesEquivalence rules, heuristic pushdown, cost estimationLinear/B-tree scan algorithms, hash/sort-merge joins

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q4(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2022 (Q4(a))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore')

---

### Q096: Explain measures of query cost and how to compute the cost of SELECTION on unsorted data :id=q096

🟡 **Medium Priority** • **2x (7 marks)** • *Theory / Numerical*

**💡 Concept in Simple Words:**

- **Measures of Query Cost:** Estimated predominantly by disk access I/O (number of block transfers $t_T$ plus number of random disk seeks $t_S$), along with CPU and network cost in distributed systems.Key Equality Selection ($\sigma_{K=v}(R)$) on Unsorted Data: Requires Linear Search; average cost is $\frac{N_b}{2}$ block transfers (stops once the unique matching record is found), and worst-case is $N_b$ block transfers, where $N_b$ is the total number of blocks in the relation.
- **Non-Key Selection on Unsorted Data:** Always scans all $N_b$ blocks since multiple matching rows may reside anywhere.

**📝 Example PQP Question (Jun 2023 Q4(b)):**

What is a measure of query cost? How can you compute the cost of the SELECTION operation on a relational table, where data is not sorted in the order of attribute on which selection is being performed ? Explain. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Measures of Query Cost:** Estimated predominantly by disk access I/O (number of block transfers $t_T$ plus number of random disk seeks $t_S$), along with CPU and network cost in distributed systems.Key Equality Selection ($\sigma_{K=v}(R)$) on Unsorted Data: Requires Linear Search; average cost is $\frac{N_b}{2}$ block transfers (stops once the unique matching record is found), and worst-case is $N_b$ block transfers, where $N_b$ is the total number of blocks in the relation.
- **Non-Key Selection on Unsorted Data:** Always scans all $N_b$ blocks since multiple matching rows may reside anywhere.

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q1(c)(v))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2023 (Q4(b))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore')

---

### Q097: Explain Hash-Join and the cost calculation for Simple Hash-Join :id=q097

⚪ **Low Priority** • **1x (7 marks)** • *Theory / Numerical*

**💡 Concept in Simple Words:**

- **Partitioning (Build) Phase:** Evaluates equi-joins / natural joins ($r \bowtie s$) by hashing both relations $r$ and $s$ on the join attribute via $h$ into matching disk partitions $r_0 \dots r_k$ and $s_0 \dots s_k$ (chosen so the smaller relation's partitions fit in main memory).
- **Probing (Join) Phase:** Loads each partition of the smaller relation into an in-memory hash table and probes it with tuples from the corresponding partition of the larger relation.
- **Simple Hash-Join Cost Formula (IGNOU Block 3 Unit 12):** Assuming no recursive partitioning is needed, partitioning reads and writes both relations ($2(b_r + b_s)$) and probing reads each partition once ($(b_r + b_s)$), giving $\text{Total Cost} = 3 \times (b_r + b_s)$ block transfers (e.g., if $b_s = 200$ and $b_r = 500$, total cost $= 3 \times 700 = 2100$ block transfers).

**📝 Example PQP Question (Jun 2024 Q4(c)):**

What is Hash-Join? Explain the cost calculation for simple Hash-Join. (7 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Partitioning (Build) Phase:** Evaluates equi-joins / natural joins ($r \bowtie s$) by hashing both relations $r$ and $s$ on the join attribute via $h$ into matching disk partitions $r_0 \dots r_k$ and $s_0 \dots s_k$ (chosen so the smaller relation's partitions fit in main memory).
- **Probing (Join) Phase:** Loads each partition of the smaller relation into an in-memory hash table and probes it with tuples from the corresponding partition of the larger relation.
- **Simple Hash-Join Cost Formula (IGNOU Block 3 Unit 12):** Assuming no recursive partitioning is needed, partitioning reads and writes both relations ($2(b_r + b_s)$) and probing reads each partition once ($(b_r + b_s)$), giving $\text{Total Cost} = 3 \times (b_r + b_s)$ block transfers (e.g., if $b_s = 200$ and $b_r = 500$, total cost $= 3 \times 700 = 2100$ block transfers).

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q4(c))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore')

---

### Q098: Explain the natural join operation and one algorithm to implement join in RDBMS :id=q098

⚪ **Low Priority** • **1x (6 marks)** • *Theory*

**💡 Concept in Simple Words:**

Natural Join ($r \bowtie s$): Equi-join over all identically named attributes between $r$ and $s$, automatically projecting out duplicate join columns.
- **Implementation Algorithm — Nested-Loop Join:** Outer loop scans every tuple $t_r \in r$; inner loop scans every tuple $t_s \in s$ and outputs $(t_r, t_s)$ whenever $t_r[\text{attr}] = t_s[\text{attr}]$.
- **Cost:** Worst-case (minimal memory) $= n_r \cdot b_s + b_r$ block transfers; Block Nested-Loop Join reduces this to $b_r \cdot b_s + b_r$ (putting the smaller relation in the outer loop).

**📝 Example PQP Question (Dec 2022 Q4(c)):**

What is a natural join operation? Explain any one algorithm that can be used to implement join operation in a RDBMS. (6 marks)

<div class="q-example-answer">

**✅ Answer:**

Natural Join ($r \bowtie s$): Equi-join over all identically named attributes between $r$ and $s$, automatically projecting out duplicate join columns.
- **Implementation Algorithm — Nested-Loop Join:** Outer loop scans every tuple $t_r \in r$; inner loop scans every tuple $t_s \in s$ and outputs $(t_r, t_s)$ whenever $t_r[\text{attr}] = t_s[\text{attr}]$.
- **Cost:** Worst-case (minimal memory) $= n_r \cdot b_s + b_r$ block transfers; Block Nested-Loop Join reduces this to $b_r \cdot b_s + b_r$ (putting the smaller relation in the outer loop).

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q4(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore')

---

### Q099: Identify and explain which relational operator has maximum query execution cost :id=q099

⚪ **Low Priority** • **1x (4 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Highest-Cost Operator:** JOIN ($\bowtie$) (and its unconditioned base Cartesian Product ($\times$)).
- **Why:** Unlike unary SELECT or PROJECT ($O(b_r)$ linear scan), a join compares combinations of tuples across two relations—producing worst-case $O(b_r \cdot b_s)$ disk I/Os in nested loops and potentially generating up to $|r| \times |s|$ intermediate tuples. Consequently, query optimizers prioritize pushing selections/projections below joins to shrink join inputs first.

**📝 Example PQP Question (Dec 2024 Q4(c)):**

Which of the relational operators has maximum query execution cost? Explain with the help of an example. (4 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Highest-Cost Operator:** JOIN ($\bowtie$) (and its unconditioned base Cartesian Product ($\times$)).
- **Why:** Unlike unary SELECT or PROJECT ($O(b_r)$ linear scan), a join compares combinations of tuples across two relations—producing worst-case $O(b_r \cdot b_s)$ disk I/Os in nested loops and potentially generating up to $|r| \times |s|$ intermediate tuples. Consequently, query optimizers prioritize pushing selections/projections below joins to shrink join inputs first.

</div>

> **🗓️ Asked In Papers:** [Dec 2024 (Q4(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')7. Master Question List and Next-Exam Predictions7.1 Master Question Index (Q001-Q099)IDTopicCanonical Question SummaryFreqTotal MarksImportanceQ001Normalization & FDsMulti-Valued Dependency (MVD), MVD vs. FD, and 4NF530.0Very HighQ002Normalization & FDsAbstract FD key finding & 2NF/3NF decomposition321.0Very HighQ003Normalization & FDsDesirable properties of decomposition (lossless & dep-pres)318.0Very HighQ004Normalization & FDsInsertion, deletion, and update anomalies313.0Very HighQ005Normalization & FDsBusiness schema FDs, PK, anomalies, 2NF/3NF232.0HighQ006Normalization & FDs3NF & BCNF with trivial and transitive FDs217.0HighQ007Normalization & FDs1NF, 2NF, and 3NF with examples216.0HighQ008Normalization & FDsDefine Functional Dependency (FD)29.0MediumQ009Normalization & FDsLossless-join decomposition with example29.0MediumQ010Normalization & FDsFunctional dependency & decomposition properties17.0LowQ011Normalization & FDsRules of data normalization15.0LowQ012Normalization & FDsDefine Third Normal Form (3NF)15.0LowQ013Normalization & FDsExplain Second Normal Form (2NF)15.0LowQ014Normalization & FDsDefine First Normal Form (1NF)12.0LowQ015Transactions & ConcurrencyTransaction definition and ACID properties853.0Very HighQ016Transactions & ConcurrencyLocking, lock types, and Two-Phase Locking (2PL)633.0Very HighQ017Transactions & ConcurrencyConcurrent problems (lost update, dirty/unrepeatable read)439.0Very HighQ018Transactions & ConcurrencySerial vs. serializable schedules, precedence test, locks421.0Very HighQ019Transactions & ConcurrencyDeadlock & Wound-Wait prevention scheme29.0MediumQ020Transactions & ConcurrencyConstruct serializable & lost-update schedules (TA, TB, TC)110.0MediumQ021Transactions & ConcurrencyTransaction state diagram + lost update/unrepeatable read110.0MediumQ022Transactions & ConcurrencyOptimistic concurrency control technique14.0LowQ023Transactions & ConcurrencyDefine transaction with example12.0LowQ024ER & EER Modeling6-step ER diagram design & relational conversion892.0Very HighQ025ER & EER ModelingWeak entity vs. strong entity313.0HighQ026ER & EER ModelingER model components & aid to database design110.0MediumQ027ER & EER ModelingER-to-Relational conversion & DBMS vs. RDBMS15.0LowQ028ER & EER ModelingEnhanced E-R (EER) model short note15.0LowQ029ER & EER ModelingGeneralization & specialization in ER model15.0LowQ030ER & EER ModelingOne-to-one (1:1) & many-to-many (M:N) relationships14.0LowQ031SQL & Advanced SQLSQL SELECT/JOIN/GROUP BY/aggregate query set866.0Very HighQ032SQL & Advanced SQLSQL DDL features & CREATE TABLE command421.0HighQ033SQL & Advanced SQLViews vs. tables, GROUP BY updatability, advantages18.0MediumQ034SQL & Advanced SQLFour SQL DML commands with examples18.0MediumQ035SQL & Advanced SQLNested queries (subqueries) in SQL15.0LowQ036SQL & Advanced SQLStored Procedures vs. Triggers14.0LowQ037Data Warehousing & MiningData Warehousing & its characteristics416.5HighQ038Data Warehousing & MiningClassification in data mining415.0HighQ039Data Warehousing & MiningData Mining, usefulness, and difference from KDD313.0HighQ040Data Warehousing & MiningData Mining vs. Data Warehousing & relation to DBMS212.0MediumQ041Data Warehousing & MiningData warehouse components, processes, and life cycle210.0MediumQ042Data Warehousing & MiningStar schema and Snowflake schema210.0MediumQ043Data Warehousing & MiningMulti-dimensional data model of DW28.5MediumQ044Data Warehousing & MiningClassification and clustering in data mining16.0LowQ045Data Warehousing & MiningDimensional table vs. Fact table14.0LowQ046Data Warehousing & MiningClassification vs. Clustering comparison14.0LowQ047Data Warehousing & MiningOperational data vs. Data Warehouse data14.0LowQ048Data Warehousing & MiningClustering in data mining12.5LowQ049Data Warehousing & MiningETL process of a data warehouse12.0LowQ050OODBMS, NoSQL & EmergingRDBMS vs. OODBMS & OODBMS features423.0HighQ051OODBMS, NoSQL & EmergingComplex data types in OODBMS/ORDBMS411.5HighQ052OODBMS, NoSQL & EmergingType inheritance, OID, and reference types212.0MediumQ053OODBMS, NoSQL & EmergingNoSQL databases & NoSQL vs. RDBMS28.0MediumQ054OODBMS, NoSQL & EmergingMultimedia databases & design challenges27.5MediumQ055OODBMS, NoSQL & EmergingLimitations of RDBMS & need for OODBMS27.5MediumQ056OODBMS, NoSQL & EmergingGeographic Information Systems (GIS) databases27.0MediumQ057OODBMS, NoSQL & EmergingData fragmentation & replication in distributed DBs15.0LowQ058OODBMS, NoSQL & EmergingDocument-based NoSQL database features15.0LowQ059OODBMS, NoSQL & EmergingGraph-based NoSQL databases15.0LowQ060OODBMS, NoSQL & EmergingKnowledge Databases short note15.0LowQ061OODBMS, NoSQL & EmergingObject-Relational Database Systems (ORDBMS)15.0LowQ062OODBMS, NoSQL & EmergingObject Definition Language (ODL)14.0LowQ063DB Recovery & SecurityLog-based recovery techniques & log files534.0Very HighQ064DB Recovery & SecurityCheckpoints and their role in recovery415.0HighQ065DB Recovery & SecurityBackward recovery vs. Forward recovery315.0HighQ066DB Recovery & SecurityDatabase authorisation (READ, INSERT, UPDATE)29.0MediumQ067DB Recovery & SecurityDatabase security & basic access control model29.0MediumQ068DB Recovery & SecurityData Recovery concept & methods28.0MediumQ069DB Recovery & SecurityDatabase security vs. data integrity28.0MediumQ070DB Recovery & SecurityTransaction execution failure types14.0LowQ071DBMS Architecture & Fund.Three-level DBMS architecture & data independence422.0HighQ072DBMS Architecture & Fund.File-based system vs. DBMS & DBMS advantages316.0HighQ073DBMS Architecture & Fund.Role of Database Manager & DBA312.0HighQ074DBMS Architecture & Fund.Physical & logical data independence210.0MediumQ075DBMS Architecture & Fund.Data Dictionary in DBMS27.0MediumQ076DBMS Architecture & Fund.Physical DBMS architecture with diagram110.0MediumQ077DBMS Architecture & Fund.Role of data models & conceptual vs. object-based15.0LowQ078DBMS Architecture & Fund.Role of File Manager in DBMS12.0LowQ079DBMS Architecture & Fund.Hierarchical data model12.0LowQ080Relational Model & AlgebraRelational algebra operations ($\sigma, \pi, \times, \cup, -, \bowtie$)534.0Very HighQ081Relational Model & AlgebraSuper key, candidate key, primary/composite key316.0HighQ082Relational Model & AlgebraEntity integrity & referential integrity constraints315.0HighQ083Relational Model & AlgebraSelf join and outer join16.0LowQ084Relational Model & AlgebraDomain, tuple, candidate key, entity/domain constraints15.0LowQ085Relational Model & AlgebraRelational Model short note15.0LowQ086Relational Model & AlgebraCompute $P \cup Q$ and $P \times Q$ on given relations15.0LowQ087File Org. & IndexingPrimary index vs. Secondary index419.0HighQ088File Org. & IndexingSequential file organization + diagram320.0HighQ089File Org. & IndexingIndex types & B-tree/hash index efficiency217.0MediumQ090File Org. & IndexingUnordered Heap file organization15.0LowQ091File Org. & IndexingFixed vs. variable-length records on HDD/SSD15.0LowQ092File Org. & IndexingHash file organization + diagram15.0LowQ093File Org. & IndexingMulti-list file organization15.0LowQ094Query Processing & Opt.Query processing & basic steps314.0HighQ095Query Processing & Opt.Query optimization vs. query evaluation213.0MediumQ096Query Processing & Opt.Query cost measures & unsorted SELECTION cost27.0MediumQ097Query Processing & Opt.Hash-Join & cost calculation for simple Hash-Join17.0LowQ098Query Processing & Opt.Natural join & join implementation algorithm16.0LowQ099Query Processing & Opt.Relational operator with maximum query cost14.0Low7.2 Next-Exam Predictions (December 2026 and Upcoming TEE Cycles)Because the latest paper in the analyzed archive is June 2026, the next cycle (December 2026 and subsequent June 2027 sessions) sits at a 1-session gap from Jun 2026 and a 2-session gap from Dec 2025. Evaluating historical repetition rates, session-gap intervals, recent-era paper density (Dec 2024–Jun 2026), and the post-2025 structural shift (8 × 5 compulsory Q1 plus multi-programme PGDCA-NEW / MSCDSA adoption) yields four high-probability priority areas for upcoming exams.Immediate Rebound of Topics Absent in June 2026: Jun 2026 omitted multi-table SQL query writing (Q031, 8/10 papers) for the only time in the 10-paper dataset (Dec 2025 tested it at Q2(a)), making an 8–10 mark 4-query SELECT/JOIN/GROUP BY/ORDER BY set on a 2–3 table schema (e.g., Employee/Department, Student/Course, or Customer/Order) a prime candidate for Q2, Q3, or Q1. Similarly, Jun 2026 contained zero Block 4 OODBMS/NoSQL questions (Q5 featured only DW Lifecycle), whereas Dec 2025 heavily emphasized Document and Graph NoSQL (Q058, Q059) and MSCDSA explicitly covers Units 13–16; expect a strong rebound in NoSQL vs. RDBMS (Q053, gap = 6), RDBMS vs. OODBMS (Q050, gap = 6), Star vs. Snowflake Schema (Q042, gap = 1), Data Mining Classification (Q038, gap = 1), and Complex Data Types (Q051, gap = 1). After Jun 2026 compressed ER modeling into a 5-mark conversion prompt (Q027), an explicit 10-mark ER design case study (Q024, gap = 2) or ER-components essay (Q026, gap = 1) is also overdue.Perennial Evergreen Core: ACID Properties and Transactions (Q015, 8/10 papers, gap = 0) has appeared in eight of the last nine sessions and carries a very high probability of returning as a 5-mark Q1 item or 6–8 mark Q4 sub-part. Neither Locking / Two-Phase Locking (Q016, gap = 2) nor Concurrent Transaction Anomalies (Q017, gap = 1) appeared in Jun 2026 (which substituted Optimistic CC and Wound-Wait), making both strong candidates for Q4. Log-Based Recovery (Q063, gap = 0) has appeared in three consecutive sessions (Dec 2024, Dec 2025, Jun 2026); expect either Q063 or Backward vs. Forward Recovery (Q065, gap = 2) alongside Query Processing Steps (Q094, gap = 1), which was absent in Jun 2026.Cyclic Normalization, Architecture, and Cost Numericals: MVD and 4NF (Q001, 5/10 papers, gap = 1) skipped Jun 2026 after four consecutive appearances (Dec 2023–Dec 2025) and is a top Q2 candidate. Because Jun 2026 tested normalization purely theoretically (Q006, Q011), expect a parameter-modified numerical—either an abstract R={A,B,C,D,E} closure/2NF/3NF decomposition (Q002, gap = 1) or a 10–15 mark business-schema anomaly-and-normalization problem (Q005, gap = 6). Three-Level DBMS Architecture (Q071, gap = 3) and Physical DBMS Architecture (Q076, gap = 4) are prime rebound candidates in Block 1 alongside Sequential/Hash File Organization (Q088/Q092) or B-Tree/Hash Indexing (Q089, gap = 1), while Block 3 Unit 12's omission in Jun 2026 points toward a 4–6 mark question on Query Optimization vs. Evaluation (Q095, gap = 8) or Selection/Hash-Join Cost (Q096/Q097, gap = 4–6).Strategic Preparation for the Modern 8 × 5 Q1 Format: Because Dec 2025 and Jun 2026 restructured Q1 into eight compulsory 5-mark items sampling all four blocks (Q1(a)–Q1(h)), you should prepare crisp one-page structured answers (definition + 3–4 comparative points or table + 1 concrete example/diagram) across Block 1 (File vs. DBMS, Data Models, Keys, Relational Algebra, Heap/Sequential/Hash Files) and Block 4 (Document/Graph NoSQL, Distributed Fragmentation, Star Schema, Classification, DW Lifecycle) so no compulsory 5-mark prompt leaves points on the table.
