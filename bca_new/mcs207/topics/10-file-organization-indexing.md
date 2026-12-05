# 10. File Organization and Indexing

> **Syllabus Units:** Block 1 Unit 4 | **Rank:** #10 | **Frequency Score:** 76.0 marks | **Coverage:** 9/10 (90%) | **Importance:** Medium
> **Coverage:** 7 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q087: Compare Primary Index and Secondary Index and justify which is more advantageous :id=q087

🟠 **High Priority** • **4x (19 marks)** • *Theory / Comparison*

**💡 Concept in Simple Words:**

FeaturePrimary IndexSecondary IndexOrdering KeyBuilt on the physical ordering key (usually PK) of a sorted fileBuilt on any non-ordering attribute (candidate key or non-key)DensitySparse (one index entry per data block / anchor record)Always Dense (one index entry per record in the file)Size & Range ScansMuch smaller index; sequential block layout makes range scans fastLarger index; matching records are scattered across random disk blocksWhich is More Advantageous & Justification: The Primary Index is structurally more advantageous for storage footprint, search speed, and range queries because it is sparse (requiring far fewer index blocks) and physically co-locates sequential keys on contiguous disk blocks, whereas secondary index lookups incur random I/O per record (though secondary indexes remain vital when querying non-PK attributes like Name).

**📝 Example PQP Question (Dec 2021 Q2(b)):**

What is the use of an index in RDBMS ? If two indexes were created in a database- one on primary key and other on secondary key, which of these two indexes will be of more advantage? Justify you answer with the help of an example. (6 marks)

<div class="q-example-answer">

**✅ Answer:**

FeaturePrimary IndexSecondary IndexOrdering KeyBuilt on the physical ordering key (usually PK) of a sorted fileBuilt on any non-ordering attribute (candidate key or non-key)DensitySparse (one index entry per data block / anchor record)Always Dense (one index entry per record in the file)Size & Range ScansMuch smaller index; sequential block layout makes range scans fastLarger index; matching records are scattered across random disk blocksWhich is More Advantageous & Justification: The Primary Index is structurally more advantageous for storage footprint, search speed, and range queries because it is sparse (requiring far fewer index blocks) and physically co-locates sequential keys on contiguous disk blocks, whereas secondary index lookups incur random I/O per record (though secondary indexes remain vital when querying non-PK attributes like Name).

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2022 (Q5(c))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2022 (Q2(d))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2026 (Q3(b)(ii))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q088: Explain sequential file organization with a diagram, advantages, and disadvantages :id=q088

🟠 **High Priority** • **3x (20 marks)** • *Diagram / Long Answer*

**💡 Concept in Simple Words:**

- **Structure:** Records are stored in physical ascending/descending order of a search key (EmpID), either contiguously in blocks or linked via block pointers in key sequence.
- **Advantages:** Fast sequential batch processing (payroll, full reports), supports binary search ($O(\log_2 N_b)$) and range queries cleanly, minimal space overhead.
- **Disadvantages:** Expensive insertions and deletions (requires shifting records or managing unsorted overflow chains, which degrade performance until periodic file reorganization).

**📝 Example PQP Question (Dec 2024 Q2(a)):**

What is a sequential file ? What is the structure of a sequential file ? Explain with the help of a diagram. List the advantages and disadvantages of using sequential files. (8 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Structure:** Records are stored in physical ascending/descending order of a search key (EmpID), either contiguously in blocks or linked via block pointers in key sequence.
- **Advantages:** Fast sequential batch processing (payroll, full reports), supports binary search ($O(\log_2 N_b)$) and range queries cleanly, minimal space overhead.
- **Disadvantages:** Expensive insertions and deletions (requires shifting records or managing unsorted overflow chains, which degrade performance until periodic file reorganization).

</div>

> **🗓️ Asked In Papers:** [Dec 2023 (Q2(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Jun 2024 (Q2(c))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Dec 2024 (Q2(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q089: Explain types of indexes (primary, clustering, secondary) and how B-trees or hash indexes enhance data access efficiency :id=q089

🟡 **Medium Priority** • **2x (17 marks)** • *Long Answer / Theory*

**💡 Concept in Simple Words:**

- **Three Ordered Index Types:** (1) Primary Index (sparse index on unique ordering key), (2) Clustering Index (sparse index on non-unique ordering attribute where records sharing a value sit in adjacent blocks), and (3) Secondary Index (dense index on any non-ordering field).B-Tree / B+-Tree Efficiency: Balanced multi-way search tree with high fan-out (typically height 3–4 for millions of rows), guaranteeing $O(\log_B N)$ disk accesses for both exact-match and range queries, while self-balancing inserts/deletes.
- **Hash Index Efficiency:** Applies $h(k)$ to map search keys directly to bucket addresses, delivering $O(1)$ constant-time equality lookups (though unsuitable for range queries).

**📝 Example PQP Question (Dec 2025 Q3(a)):**

Explain the different types of indexes used in file organization. How do index structures like B-trees or hash indexes enhance data access efficiency ? (10 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Three Ordered Index Types:** (1) Primary Index (sparse index on unique ordering key), (2) Clustering Index (sparse index on non-unique ordering attribute where records sharing a value sit in adjacent blocks), and (3) Secondary Index (dense index on any non-ordering field).B-Tree / B+-Tree Efficiency: Balanced multi-way search tree with high fan-out (typically height 3–4 for millions of rows), guaranteeing $O(\log_B N)$ disk accesses for both exact-match and range queries, while self-balancing inserts/deletes.
- **Hash Index Efficiency:** Applies $h(k)$ to map search keys directly to bucket addresses, delivering $O(1)$ constant-time equality lookups (though unsuitable for range queries).

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q3(c))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Dec 2025 (Q3(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q090: Describe unordered Heap file organization with its advantages and disadvantages :id=q090

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Structure:** New records are simply appended wherever free space exists (typically the last data page), with no physical ordering by any key.
- **Advantages:** Fastest $O(1)$ bulk inserts, zero index/sort maintenance overhead, ideal for small tables or staging logs.
- **Disadvantages:** Equality searches require full linear scan ($N_b / 2$ average, $N_b$ worst-case), deletions create fragmented free space requiring compaction, and sorting/grouping is slow.

**📝 Example PQP Question (Jun 2026 Q1(g)):**

Describe Unordered Heap file organization. Give advantages and disadvantages of heap files. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Structure:** New records are simply appended wherever free space exists (typically the last data page), with no physical ordering by any key.
- **Advantages:** Fastest $O(1)$ bulk inserts, zero index/sort maintenance overhead, ideal for small tables or staging logs.
- **Disadvantages:** Equality searches require full linear scan ($N_b / 2$ average, $N_b$ worst-case), deletions create fragmented free space requiring compaction, and sorting/grouping is slow.

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q1(g))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q091: Compare fixed-length records with variable-length records and discuss their storage on HDD and SSD :id=q091

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer / Comparison*

**💡 Concept in Simple Words:**

- **Fixed-Length vs. Variable-Length Records:** Fixed-length allocates a uniform byte size per record (simple offset arithmetic i * L and easy free-list deletion, but wastes space on VARCHAR/nulls); variable-length packs fields tightly using length prefixes/delimiters and a slotted-page structure (saves space, handles varying text, but complicates in-place updates).
- **Storage on HDD (Magnetic Disk):** Mechanical seek time and rotational latency dominate, so contiguous sequential page allocation and minimizing fragmentation are critical—making variable-length page compaction important to reduce seeks.
- **Storage on SSD (Flash Storage):** Random reads are near-instant (no mechanical seek), so scattered variable-length pages incur little read penalty; however, SSD write amplification and block-erase cycles mean frequent in-place variable-record splits/rewrites wear flash cells faster unless buffered in append-friendly pages.

**📝 Example PQP Question (Jun 2026 Q1(f)):**

Compare fixed length records with variable length records. How is the storage of these two types of records performed on HDD or SSD? Discuss. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Fixed-Length vs. Variable-Length Records:** Fixed-length allocates a uniform byte size per record (simple offset arithmetic i * L and easy free-list deletion, but wastes space on VARCHAR/nulls); variable-length packs fields tightly using length prefixes/delimiters and a slotted-page structure (saves space, handles varying text, but complicates in-place updates).
- **Storage on HDD (Magnetic Disk):** Mechanical seek time and rotational latency dominate, so contiguous sequential page allocation and minimizing fragmentation are critical—making variable-length page compaction important to reduce seeks.
- **Storage on SSD (Flash Storage):** Random reads are near-instant (no mechanical seek), so scattered variable-length pages incur little read penalty; however, SSD write amplification and block-erase cycles mean frequent in-place variable-record splits/rewrites wear flash cells faster unless buffered in append-friendly pages.

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q1(f))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q092: Explain hash file organization with a diagram :id=q092

⚪ **Low Priority** • **1x (5 marks)** • *Diagram / Theory*

**💡 Concept in Simple Words:**

- **Mechanism:** Computes a hash function $h(K)$ on the record's hash key $K$ (e.g., K mod M) to obtain the physical bucket/block address directly without traversing an index tree.
- **Collision & Overflow Handling:** When a bucket fills, overflow chaining links overflow blocks to the primary bucket; dynamic hashing (extendible/linear hashing) grows buckets gracefully as file size expands.
- **Trade-Off:** $O(1)$ equality access (WHERE id = 105), poor for range scans (WHERE id BETWEEN 100 AND 200).

**📝 Example PQP Question (Jun 2025 Q2(d)):**

What is hash file organisation? Explain with the help of a diagram. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Mechanism:** Computes a hash function $h(K)$ on the record's hash key $K$ (e.g., K mod M) to obtain the physical bucket/block address directly without traversing an index tree.
- **Collision & Overflow Handling:** When a bucket fills, overflow chaining links overflow blocks to the primary bucket; dynamic hashing (extendible/linear hashing) grows buckets gracefully as file size expands.
- **Trade-Off:** $O(1)$ equality access (WHERE id = 105), poor for range scans (WHERE id BETWEEN 100 AND 200).

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q2(d))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q093: Explain multi-list file organization :id=q093

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Concept:** Combines indexed attribute directories with linked lists of records inside the data file—one directory header per secondary attribute value pointing to the first matching record, which links via a pointer field to the next matching record (Dept = 'CS' → Rec1 → Rec7 → Rec12 → NULL).
- **Pros & Cons:** Supports multi-key queries cleanly; however, searching along long pointer chains causes multiple random disk accesses and complicates deletions (updating pointers across lists).

**📝 Example PQP Question (Jun 2024 Q5(i)):**

Write short notes on the following: (i) Multi-list file organization (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Concept:** Combines indexed attribute directories with linked lists of records inside the data file—one directory header per secondary attribute value pointing to the first matching record, which links via a pointer field to the next matching record (Dept = 'CS' → Rec1 → Rec7 → Rec12 → NULL).
- **Pros & Cons:** Supports multi-key queries cleanly; however, searching along long pointer chains causes multiple random disk accesses and complicates deletions (updating pointers across lists).

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q5(i))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore')
