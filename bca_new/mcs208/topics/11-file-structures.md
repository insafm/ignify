# 11. File Structures

> **Syllabus Unit:** Block 4 Unit 12 | **Rank:** #11 | **Frequency Score:** 25 marks | **Coverage:** 2/10 (20%) | **Importance:** Medium
> **Coverage:** 3 canonical questions (`Q071–Q073`) from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q071: Explain need and key drivers for file organization and describe Indexed Sequential File Organization :id=q071

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Long Answer*

**💡 Concept in Simple Words:**
Just like a textbook has a table of contents (Index) pointing to chapters (Sequential pages), **Indexed Sequential File Organization (ISFO)** keeps records sorted on disk and maintains a small index table so you can either jump straight to a key or read sequentially.

**📝 Example PQP Question (Dec 2025 Q3(b)):**

What is need of file organisation ? What are key drivers for file organization ? Explain indexed sequential file organization. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Need & Key Drivers for File Organization:**
   - **Fast Record Retrieval:** Minimizes disk seeks when searching for specific records.
   - **Efficient Updates:** Supports fast insertion, modification, and deletion without rewriting the entire file.
   - **Data Consistency & Integrity:** Prevents duplicate or conflicting records.
   - **Storage Optimization:** Minimizes wasted disk blocks and index overhead.
2. **Indexed Sequential File Organization (ISFO):**
   - **Architecture:** Separates storage into two parts:
     1. **Data File:** Records stored in **sequential order** by primary key across disk blocks.
     2. **Index File:** A smaller hierarchical/tree index storing `(key, block_pointer)` pairs pointing to the starting address of each data block.
   - **How It Works:** To find a record, binary search or traverse the small **Index File** (often cached in RAM) to locate the exact disk block, then scan sequentially within that single block.
   - **Advantages & Trade-off:** Supports both **fast random lookup** and **ordered sequential batch processing**, at the cost of extra disk space and index maintenance on inserts/deletes.

</div>

> **🗓️ Asked In Papers:** [Dec 2025 (Q3(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2025.pdf ':ignore')

---

### Q072: Define Direct File Organization (DFO) and explain use of hashing and hash function in DFO with example :id=q072

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Numerical / Long Answer*

**💡 Concept in Simple Words:**
Instead of scanning a file from the beginning or looking up an index table, **Direct File Organization** feeds a record's key into a math formula (`hash function`) to compute its exact disk bucket address in $O(1)$ time.

**📝 Example PQP Question (Jun 2026 Q1(e)):**

What is Direct File Organization (DFO)? Explain the use of hashing and hash function in DFO with the help of an example. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Direct File Organization (DFO):** A random-access file organization on Direct Access Storage Devices (DASD, such as HDD/SSD) where each record's key maps directly to its physical disk block/bucket address without sequential scanning.
2. **Role of Hashing & Hash Function:**
   - A **hash function $h(k)$** converts an integer or alphanumeric record key $k$ into a relative bucket address in $O(1)$ time.
   - Collisions (two keys mapping to the same bucket) are handled via **overflow buckets (chaining)** or **open addressing (probing)**.
3. **Example:** Suppose employee records are stored across `10` disk buckets (`0..9`) using $h(\text{EmpID}) = \text{EmpID} \bmod 10$:
   - `EmpID = 104` $\rightarrow$ `104 % 10 = 4` (stored directly in **Bucket 4**).
   - `EmpID = 209` $\rightarrow$ `209 % 10 = 9` (stored directly in **Bucket 9**).
   - `EmpID = 314` $\rightarrow$ `314 % 10 = 4` (collides at **Bucket 4**, placed in the next free slot or linked overflow bucket).

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q1(e))](/bca_new/mcs208/pqp/MCS-208_June_2026.pdf ':ignore')

---

### Q073: Define Sequential File Organization and explain its advantages :id=q073

🟡 **Medium Priority** • **1x (5 marks)** • *Theory / Short Answer*

**📝 Example PQP Question (Jun 2026 Q3(c)):**

What is sequential file organization ? Explain its advantages. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definition:** File structure storing and accessing records strictly sequentially (as arrival-ordered **Pile Files** or key-ordered **Sorted Files**).
2. **Advantages:** Simple implementation, maximum storage efficiency (no index overhead), well suited for batch processing and long-term archival, and compatible with low-cost tape media.

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q3(c))](/bca_new/mcs208/pqp/MCS-208_June_2026.pdf ':ignore')
