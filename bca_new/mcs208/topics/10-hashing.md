# 10. Hashing

> **Syllabus Unit:** Block 4 Unit 10 | **Rank:** #10 | **Frequency Score:** 30 marks | **Coverage:** 3/10 (30%) | **Importance:** Medium
> **Coverage:** 2 canonical questions (`Q069–Q070`) from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q069: Define Hashing and explain how a hash function maps data into a hash table with an example :id=q069

🟠 **High Priority** • **2x (20 marks)** • *Theory / Numerical / Long Answer*

**💡 Concept in Simple Words:**
Instead of searching through an entire list, a hash function turns a key (like an ID number) straight into an array index (`key % table_size`), giving instant $O(1)$ average lookup.

**📝 Example PQP Question (Dec 2024 Q1(a)):**

What is hashing? How is a hash function utilized to map data into a hash table ? Explain with an example. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Hashing:** Technique converting keys into compact array indices via a **hash function $h(k)$** to support $O(1)$ average lookup, insertion, and deletion.
2. **Hash Function Traits:** Fast computation, uniform distribution, deterministic output, and minimal collisions.
3. **Example ($h(k) = k \bmod 10$ on size-10 table):**
   - `1234` $\rightarrow$ `4`
   - `0051` $\rightarrow$ `1`
   - `9875` $\rightarrow$ `5`
   - `5828` $\rightarrow$ `8`
   - **Load Factor:** $\alpha = n / m$ (ratio of stored keys $n$ to table slots $m$).

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q5(b))](/bca_new/mcs208/pqp/MCS-208_Dec_2022.pdf ':ignore'), [Dec 2024 (Q1(a))](/bca_new/mcs208/pqp/MCS-208_Dec_2024.pdf ':ignore')

---

### Q070: Explain collision in Hashing and methods employed to address collisions :id=q070

🟡 **Medium Priority** • **1x (10 marks)** • *Theory / Numerical / Long Answer*

**💡 Concept in Simple Words:**
A collision happens when two different keys land on the same table slot (e.g., `24 % 10 = 4` and `4874 % 10 = 4`). You resolve it either by hanging a linked list off that slot (**Separate Chaining**) or probing for the next empty slot inside the table (**Open Addressing**).

**📝 Example PQP Question (Jun 2025 Q1(d)):**

Explain what is collision in the context of 'hashing'. What methods can be employed to address collisions ? (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Collision:** Occurs when two distinct keys hash to the same slot ($h(k_1) = h(k_2)$, e.g., `24 mod 10 = 4` and `4874 mod 10 = 4`).
2. **Collision Resolution Methods:**
   - **Separate Chaining:** Each table slot maintains a linked list of colliding keys (allows load factor $\alpha > 1$).
   - **Linear Probing (Open Addressing):** $h(k, i) = (h(k) + i) \bmod m$; simple but suffers from **primary clustering**.
   - **Quadratic Probing (Open Addressing):** $h(k, i) = (h(k) + i^2) \bmod m$; avoids primary clustering but suffers from **secondary clustering**.
   - **Double Hashing (Open Addressing):** $h(k, i) = (h_1(k) + i \cdot h_2(k)) \bmod m$; avoids both primary and secondary clustering.

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q1(d))](/bca_new/mcs208/pqp/MCS-208_June_2025.pdf ':ignore')
