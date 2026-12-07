# 11. Query Processing and Optimization

> **Syllabus Units:** Block 3 Unit 12 | **Rank:** #11 | **Frequency Score:** 51.0 marks | **Coverage:** 8/10 (80%) | **Importance:** Low
> **Coverage:** 6 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q094: Explain query processing and list its basic steps :id=q094

🟠 **High Priority** • **3x (14 marks)** • *Theory*

**💡 Concept in Simple Words:**

Query Processing works in three stages: **Parse & Translate** SQL into relational algebra, **Optimize** by picking the cheapest execution plan, and **Evaluate** the plan to return rows.

**📝 Example PQP Question (Jun 2024 Q1(c)):**

What is query processing? List the basic steps in query processing. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Query Processing:** Translating a high-level declarative SQL query into an efficient sequence of physical disk operations to retrieve the result.
- **Three Basic Steps:**
  1. **Parsing and Translation:** Checks SQL syntax/semantics against the Data Dictionary and converts it into a **Relational Algebra** expression.
  2. **Query Optimization:** Uses algebraic equivalences and catalog statistics to choose the **lowest-cost execution plan**.
  3. **Query Evaluation:** Executes the chosen physical operators (scans, joins, sorting) to return result tuples.

</div>

> **🗓️ Asked In Papers:** [Dec 2023 (Q5(iv))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Jun 2024 (Q1(c))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Dec 2025 (Q4(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q095: Explain query optimization and how it differs from query evaluation :id=q095

🟡 **Medium Priority** • **2x (13 marks)** • *Theory / Comparison*

**💡 Concept in Simple Words:**

**Query Optimization** chooses *how* to run a query with minimal disk I/O; **Query Evaluation** actually executes that chosen physical plan on the data blocks.

**📝 Example PQP Question (Jun 2022 Q4(a)):**

What is meant by the term "Query Optimisation" ? Explain with the help of an example. How is query optimisation different from query evaluation ? (7 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Query Optimization:** Selecting the most efficient physical execution plan (lowest disk I/O and CPU cost) among equivalent relational algebra trees.
  - *Example:* Rewriting $\sigma_{\text{dept='CS'}}(E \bowtie D)$ into $(\sigma_{\text{dept='CS'}}(E)) \bowtie D$ reduces intermediate join size dramatically.
- **Optimization vs. Evaluation:** **Optimization** *plans* the cheapest strategy before execution; **Evaluation** *executes* the chosen physical operators (hash-join, index scan) on disk blocks.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q4(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2022 (Q4(a))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore')

---

### Q096: Explain measures of query cost and how to compute the cost of SELECTION on unsorted data :id=q096

🟡 **Medium Priority** • **2x (7 marks)** • *Theory / Numerical*

**💡 Concept in Simple Words:**

Scanning an unsorted file of $N_b$ blocks takes $N_b$ blocks in the worst case and $N_b / 2$ blocks on average (until the matching record is found).

**📝 Example PQP Question (Jun 2023 Q4(b)):**

What is a measure of query cost? How can you compute the cost of the SELECTION operation on a relational table, where data is not sorted in the order of attribute on which selection is being performed ? Explain. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Measure of Query Cost:** Total elapsed time dominated by **disk I/O**—specifically the number of **disk block transfers** ($b$) and **disk seeks** ($S$).
- **Linear Search Selection Cost on Unsorted Data (with $N_b$ blocks):**
  - *Equality on a key attribute:* Stops as soon as the single match is found $\implies$ **Average cost = $N_b / 2$** block transfers; **Worst case = $N_b$**.
  - *Non-key attribute (multiple matches possible):* Must scan all blocks $\implies$ **Cost = $N_b$** block transfers.

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q1(c)(v))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2023 (Q4(b))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore')

---

### Q097: Explain Hash-Join and the cost calculation for Simple Hash-Join :id=q097

⚪ **Low Priority** • **1x (7 marks)** • *Theory / Numerical*

**💡 Concept in Simple Words:**

A **Simple Hash-Join** (with no recursive partitioning) partitions both relations and probes them, costing $3(b_r + b_s)$ block transfers—far cheaper than nested loops.

**📝 Example PQP Question (Jun 2024 Q4(c)):**

What is Hash-Join? Explain the cost calculation for simple Hash-Join. (7 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Hash-Join:** A join algorithm for equi-joins ($R \bowtie_{R.A=S.B} S$) that uses a hash function $h$ to partition both relations into matching buckets, so only tuples in the same bucket need comparison.
- **Simple Hash-Join Cost (no recursive partitioning):**
  1. Read $R$ and $S$ and write their partitions to disk: $2(b_r + b_s)$ block transfers.
  2. Read each partition pair back to probe/join in memory: $(b_r + b_s)$ block transfers.
  - **Total Cost $\approx 3(b_r + b_s)$** block transfers (where $b_r, b_s$ are block counts of $R, S$).

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q4(c))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore')

---

### Q098: Explain the natural join operation and one algorithm to implement join in RDBMS :id=q098

⚪ **Low Priority** • **1x (6 marks)** • *Theory*

**💡 Concept in Simple Words:**

Query cost is dominated by **disk I/O** (number of block transfers and seeks), so optimizers push filters ($\sigma$) and projections ($\pi$) down before expensive joins ($\bowtie$).

**📝 Example PQP Question (Dec 2022 Q4(c)):**

What is a natural join operation? Explain any one algorithm that can be used to implement join operation in a RDBMS. (6 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Natural Join ($R \bowtie S$):** Combines tuples from $R$ and $S$ that have equal values on all common attributes, eliminating duplicate join columns.
- **Sort-Merge Join Algorithm:**
  1. Sort $R$ and $S$ externally on the join attribute(s) (if not already sorted).
  2. Scan both sorted relations concurrently with two pointers, outputting matching pairs in a single merge pass.
  - *Cost:* $b_r + b_s$ transfers (if already sorted), far faster than $b_r \times b_s$ nested-loop join.

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q4(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore')

---

### Q099: Identify and explain which relational operator has maximum query execution cost :id=q099

⚪ **Low Priority** • **1x (4 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

Among relational operators, **Join ($\bowtie$) and Cartesian Product ($\times$)** are the most expensive because they combine two relations (up to $b_r \times b_s$ I/Os in naive nested loops).

**📝 Example PQP Question (Dec 2024 Q4(c)):**

Which of the relational operators has maximum query execution cost? Explain with the help of an example. (4 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Highest-Cost Operators:** **Cartesian Product ($R \times S$)** and **Join ($R \bowtie S$)** have the maximum query execution cost because they combine every tuple of $R$ with tuples of $S$.
- **Example:** Using a naive block nested-loop join on two unsorted tables with $b_r = 1{,}000$ and $b_s = 500$ blocks requires up to $b_r + b_r \times b_s = 501{,}000$ block transfers (whereas selection $\sigma$ on the same table takes at most $1{,}000$).

</div>

> **🗓️ Asked In Papers:** [Dec 2024 (Q4(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')
