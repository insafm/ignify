# 10. File Organization and Indexing

> **Syllabus Units:** Block 1 Unit 4 | **Rank:** #10 | **Frequency Score:** 76.0 marks | **Coverage:** 9/10 (90%) | **Importance:** Medium
> **Coverage:** 7 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q087: Compare Primary Index and Secondary Index and justify which is more advantageous :id=q087

🟠 **High Priority** • **4x (19 marks)** • *Theory / Comparison*

**💡 Concept in Simple Words:**

A **Primary Index** is like dictionary thumb-tabs on an already-sorted file (**Sparse**, max 1 per file); a **Secondary Index** is like a textbook back-index on an unsorted field (**Dense**, multiple allowed).

**📝 Example PQP Question (Dec 2021 Q2(b)):**

What is the use of an index in RDBMS ? If two indexes were created in a database- one on primary key and other on secondary key, which of these two indexes will be of more advantage? Justify you answer with the help of an example. (6 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Use of an Index:** An auxiliary data structure `(key, pointer)` that speeds up record retrieval without scanning the entire data file.
- **Primary Key Index vs. Secondary Key Index:**
  - **Primary Index:** Built on the physical ordering key; **sparse** (one entry per data block); at most one per file.
  - **Secondary Index:** Built on a non-ordering field; **dense** (one entry per record); multiple allowed.
- **Which is More Advantageous?** The **Primary Index** is more advantageous for both storage and range/sequential queries because it is smaller (fewer index blocks) and matching records are physically clustered in consecutive blocks.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2022 (Q5(c))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2022 (Q2(d))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2026 (Q3(b)(ii))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q088: Explain sequential file organization with a diagram, advantages, and disadvantages :id=q088

🟠 **High Priority** • **3x (20 marks)** • *Diagram / Long Answer*

**💡 Concept in Simple Words:**

A **Sequential File** keeps records ordered by a search key (great for range scans), whereas a **Hash File** maps a key directly to a bucket address for $O(1)$ exact-match lookups.

**📝 Example PQP Question (Dec 2024 Q2(a)):**

What is a sequential file ? What is the structure of a sequential file ? Explain with the help of a diagram. List the advantages and disadvantages of using sequential files. (8 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Sequential File:** Records are stored in physical **sorted order** of a search key (e.g., `Emp_ID`), linked across blocks by block pointers.
  ```text
  [101 | Data] -> [105 | Data] -> [112 | Data] -> [120 | Data]
  ```
- **Advantages:** Fast sequential processing and range queries (`WHERE id BETWEEN 100 AND 200`).
- **Disadvantages:** Expensive insertions/deletions (requires shifting records or managing overflow chains).

</div>

> **🗓️ Asked In Papers:** [Dec 2023 (Q2(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Jun 2024 (Q2(c))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Dec 2024 (Q2(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q089: Explain types of indexes (primary, clustering, secondary) and how B-trees or hash indexes enhance data access efficiency :id=q089

🟡 **Medium Priority** • **2x (17 marks)** • *Long Answer / Theory*

**💡 Concept in Simple Words:**

**B-Tree / B+Tree Indexes** keep keys balanced for $O(\log_B N)$ range and point queries, while **Hash Indexes** give $O(1)$ equality lookups but cannot do range scans.

**📝 Example PQP Question (Dec 2025 Q3(a)):**

Explain the different types of indexes used in file organization. How do index structures like B-trees or hash indexes enhance data access efficiency ? (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Types of Indexes:** Primary (sparse, ordering key), Clustering (sparse, non-key ordering field), Secondary (dense, non-ordering field), and Multilevel B+Tree / Hash indexes.
2. **How B-Trees & Hash Indexes Enhance Efficiency:**
   - **B / B+Tree Indexes:** Keep search keys in a balanced tree of fanout $B$, guaranteeing $O(\log_B N)$ disk I/Os for both exact-match and **range** queries (via linked leaf nodes).
   - **Hash Indexes:** Apply $h(\text{key})$ to jump directly to a bucket in **$O(1)$** I/O for equality lookups (`WHERE id = 105`).

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q3(c))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Dec 2025 (Q3(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q090: Describe unordered Heap file organization with its advantages and disadvantages :id=q090

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

A **Heap (Unordered) File** simply appends new records wherever space is free—fast inserts, but searching requires a full linear scan.

**📝 Example PQP Question (Jun 2026 Q1(g)):**

Describe Unordered Heap file organization. Give advantages and disadvantages of heap files. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Unordered Heap File:** New records are simply appended wherever free space exists (typically the last block), with no sorting.
- **Advantages:** Fast $O(1)$ record insertion; zero sorting/reorganization overhead.
- **Disadvantages:** Searching requires a full linear scan ($N_b / 2$ blocks on average, $N_b$ worst case); deletion leaves fragmented free space.

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q1(g))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q091: Compare fixed-length records with variable-length records and discuss their storage on HDD and SSD :id=q091

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer / Comparison*

**💡 Concept in Simple Words:**

**Fixed-Length Records** make byte-offset math trivial on HDD/SSD but waste space on short strings; **Variable-Length Records** pack data tightly using slotted-page offsets.

**📝 Example PQP Question (Jun 2026 Q1(f)):**

Compare fixed length records with variable length records. How is the storage of these two types of records performed on HDD or SSD? Discuss. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

| Feature | Fixed-Length Records | Variable-Length Records |
| :--- | :--- | :--- |
| **Record Size** | Every record occupies identical byte length $L$. | Length varies per record (`VARCHAR`, `NULL`s). |
| **HDD/SSD Storage** | Packed sequentially; record $i$ offset is $i \times L$ (fast random access, no fragmentation, wastes space on short values). | Uses **slotted-page structure** (header offset array + records growing from page end) on HDD/SSD blocks to avoid wasted space. |

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q1(f))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q092: Explain hash file organization with a diagram :id=q092

⚪ **Low Priority** • **1x (5 marks)** • *Diagram / Theory*

**💡 Concept in Simple Words:**

A **Multi-List File Organization** threads records sharing the same attribute value into linked lists, letting you follow pointers without scanning the whole file.

**📝 Example PQP Question (Jun 2025 Q2(d)):**

What is hash file organisation? Explain with the help of a diagram. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Hash File Organization:** Computes a hash function $h(K)$ on a record's search key $K$ to map directly to its disk bucket address.
  ```text
  Key K=105 --> [ h(K) = K mod 5 ] --> Bucket 0: [105 | ... ]
  ```
- **Collisions:** Handled via **open addressing** or **chaining** (overflow buckets). Provides $O(1)$ average lookup for equality queries (`K = 105`), though unsuitable for range queries.

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q2(d))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q093: Explain multi-list file organization :id=q093

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

A **Clustering Index** is built on a non-key ordering field (e.g., `Dept_ID`), grouping all matching records into consecutive blocks with one sparse index entry per distinct value.

**📝 Example PQP Question (Jun 2024 Q5(i)):**

Write short notes on the following: (i) Multi-list file organization (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Multi-List File Organization:** Maintains multiple linked lists (chains) through the data file—one linked list per distinct value of each indexed attribute (e.g., one chain for `Dept='CS'`, another for `City='Delhi'`).
- **Pros/Cons:** Supports multi-attribute queries without duplicating records, though traversing long chains increases disk seeks compared to inverted bitmap/B+tree indexes.

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q5(i))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore')
