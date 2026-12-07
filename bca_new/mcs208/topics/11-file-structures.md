# 11. File Structures

> **Syllabus Unit:** Block 4 Unit 12 | **Rank:** #11 | **Frequency Score:** 25 marks | **Coverage:** 2/10 (20%) | **Importance:** Medium
> **Coverage:** 3 canonical questions (`Q071–Q073`) from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q071: Explain need and key drivers for file organization and describe Indexed Sequential File Organization :id=q071

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Long Answer*

**📝 Example PQP Question (Dec 2025 Q3(b)):**

What is need of file organisation ? What are key drivers for file organization ? Explain indexed sequential file organization. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Need & Key Drivers:** Optimizes record retrieval speed, improves insert/update/delete efficiency, enforces data consistency without duplicates, and optimizes disk storage utilization.
2. **Indexed Sequential File Organization (ISFO):** Decouples a hierarchical tree **Index File** (static or dynamic, accessed directly) from a sequentially ordered **Data File**, supporting both fast direct key lookup and sequential scanning at the cost of extra index storage.

</div>

> **🗓️ Asked In Papers:** [Dec 2025 (Q3(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2025.pdf ':ignore')

---

### Q072: Define Direct File Organization (DFO) and explain use of hashing and hash function in DFO with example :id=q072

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Numerical / Long Answer*

**📝 Example PQP Question (Jun 2026 Q1(e)):**

What is Direct File Organization (DFO)? Explain the use of hashing and hash function in DFO with the help of an example. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Direct File Organization (DFO):** Random-access file organization on Direct Access Storage Devices (DASD) where each record key maps directly to its physical disk block address.
2. **Role of Hashing:** Modulo or other hash functions convert integer/alphanumeric keys into disk addresses in $O(1)$ time, resolving collisions via separate chaining or open addressing (e.g., mapping employee IDs via `ID mod 10` to buckets `0..9`).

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
