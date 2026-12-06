# 09. Relational Model and Algebra

> **Syllabus Units:** Block 1 Unit 2 | **Rank:** #9 | **Frequency Score:** 86.0 marks | **Coverage:** 9/10 (90%) | **Importance:** Medium
> **Coverage:** 7 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q080: Explain relational algebra operations (Selection, Projection, Cartesian Product, Union, Set Difference, Join/Theta Join) with examples :id=q080

🔴 **Very High Priority** • **5x (34 marks)** • *Long Answer / Theory*

**💡 Concept in Simple Words:**

Relational Algebra is the math behind SQL: **Selection ($\sigma$)** filters rows, **Projection ($\pi$)** picks columns, **Cartesian Product ($\times$)** pairs all rows, and **Join ($\bowtie$)** matches related rows.

**📝 Example PQP Question (Jun 2024 Q1(e)):**

Explain the following basic relational operations with the help of an appropriate examples for each :
(i) SELECTION
(ii) PROJECTION
(iii) CARTESIAN PRODUCT
(iv) JOIN (10 marks)

<div class="q-example-answer">

**✅ Answer:**

Let `Student(Sid, Name, Dept)` and `Dept(Dept, HOD)`:
1. **Selection ($\sigma_{\text{cond}}(R)$):** Filters **rows** matching a condition.
   - *Example:* $\sigma_{\text{Dept='CS'}}(\text{Student})$ returns only CS students.
2. **Projection ($\pi_{\text{cols}}(R)$):** Selects specified **columns** and removes duplicates.
   - *Example:* $\pi_{\text{Name, Dept}}(\text{Student})$.
3. **Cartesian Product ($R \times S$):** Pairs every tuple of $R$ with every tuple of $S$ ($|R| \times |S|$ rows).
   - *Example:* `Student × Dept`.
4. **Join ($R \bowtie_{\theta} S$):** Combines matching tuples from $R$ and $S$ (e.g., `Student ⋈ Dept` matches on `Dept`).

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q5(a))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Jun 2023 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Jun 2024 (Q1(e))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Jun 2025 (Q2(c))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Jun 2026 (Q1(d))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q081: Define super key, candidate key, and primary key (including composite primary keys) with examples :id=q081

🟠 **High Priority** • **3x (16 marks)** • *Theory*

**💡 Concept in Simple Words:**

A **Super Key** uniquely identifies a row (even with extra columns), a **Candidate Key** is a minimal Super Key, and the **Primary Key** is the one Candidate Key chosen as the table's main ID.

**📝 Example PQP Question (Jun 2026 Q1(c)):**

Define super key and primary key. Can a composite key be a primary key? Justify. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Super Key:** Any set of attributes $K$ that uniquely identifies every tuple in a relation (e.g., `{RollNo}` or `{RollNo, Name}`).
- **Primary Key:** A **minimal** super key (candidate key) chosen by the designer to uniquely identify rows (`NOT NULL` and unique).
- **Can a Composite Key be a Primary Key?** **Yes.** When no single attribute is unique on its own, a minimal combination of 2+ attributes (e.g., `(Student_ID, Course_Code)` in `Enrollment`) serves as the **Composite Primary Key**.

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2025 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Jun 2026 (Q1(c))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q082: Explain entity integrity, referential integrity, and general integrity constraints with examples :id=q082

🟠 **High Priority** • **3x (15 marks)** • *Theory*

**💡 Concept in Simple Words:**

**Entity Integrity** forbids `NULL` in a Primary Key so every row is identifiable; **Referential Integrity** ensures a Foreign Key always points to an existing parent row (or is `NULL`).

**📝 Example PQP Question (Jun 2024 Q3(a)):**

Explain entity integrity and referential integrity constraints of a relation with the help of a suitable example. (6 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Entity Integrity Constraint:** No attribute of a `PRIMARY KEY` may be `NULL`, ensuring every row represents a uniquely identifiable entity.
   - *Example:* In `Student(RollNo, Name)`, `RollNo` cannot be `NULL`.
2. **Referential Integrity Constraint:** A `FOREIGN KEY` value in a child table must either match an existing `PRIMARY KEY` value in the referenced parent table or be `NULL`.
   - *Example:* In `Enrollment(RollNo, CourseID)`, every `CourseID` must exist in `Course(CourseID)`.

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q1(e))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Jun 2024 (Q3(a))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Dec 2024 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q083: Explain self join and outer join in relational databases/SQL with examples :id=q083

⚪ **Low Priority** • **1x (6 marks)** • *Theory*

**💡 Concept in Simple Words:**

A **Self Join** joins a table to itself (e.g., matching Employees to their Managers in the same `Employee` table) using table aliases.

**📝 Example PQP Question (Dec 2024 Q3(c)):**

Explain the self join and outer join. (6 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Self Join:** Joining a table to **itself** using aliases to compare rows within the same table.
   - *Example:* `SELECT E.Name, M.Name AS Manager FROM Emp E JOIN Emp M ON E.Mgr_ID = M.Emp_ID;`
2. **Outer Join:** Preserves unmatched rows by padding missing columns with `NULL`:
   - **`LEFT OUTER JOIN`:** Keeps all rows from the left table.
   - **`RIGHT OUTER JOIN`:** Keeps all rows from the right table.
   - **`FULL OUTER JOIN`:** Keeps all rows from both tables.

</div>

> **🗓️ Asked In Papers:** [Dec 2024 (Q3(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q084: Explain Domain, Tuple, Candidate keys, Entity Integrity constraint, and Domain constraints in the context of Relations :id=q084

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

An **Inner Join** keeps only matching rows, whereas an **Outer Join** (`LEFT`, `RIGHT`, `FULL`) preserves unmatched rows by padding the missing side with `NULL`s.

**📝 Example PQP Question (Dec 2025 Q1(b)):**

Explain the following terms in the context of Relations :
(i) Domain
(ii) Tuple
(iii) Candidate keys
(iv) Entity Integrity constraint
(v) Domain constraints (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **(i) Domain:** The set of permitted atomic values for an attribute (e.g., `Age` $\in [1..120]$).
- **(ii) Tuple:** A single row (record) in a relation representing one entity instance.
- **(iii) Candidate Keys:** Minimal super keys capable of uniquely identifying every tuple (e.g., `RollNo`, `Email`).
- **(iv) Entity Integrity Constraint:** Primary key attributes cannot contain `NULL` values.
- **(v) Domain Constraints:** Every attribute value in a tuple must belong to that attribute's declared domain/type.

</div>

> **🗓️ Asked In Papers:** [Dec 2025 (Q1(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q085: Write a short note on the Relational Model :id=q085

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

In the Relational Model, a **Relation** is a table, a **Tuple** is a row, an **Attribute** is a column, and a **Domain** is the set of allowed atomic values.

**📝 Example PQP Question (Dec 2024 Q5(g)):**

Write short notes on any four of the following ; (g) Relational Model (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Relational Model (E.F. Codd):** Represents data as a collection of **relations (2D tables)** consisting of named **attributes (columns)** and unordered **tuples (rows)**.
- **Core Elements:** Domains, Keys (Super, Candidate, Primary, Foreign), Integrity Constraints (Domain, Entity, Referential), and formal query languages (**Relational Algebra** & **Relational Calculus**).

</div>

> **🗓️ Asked In Papers:** [Dec 2024 (Q5(g))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q086: Compute Union and Cartesian Product on two given relations P and Q :id=q086

⚪ **Low Priority** • **1x (5 marks)** • *Numerical*

**💡 Concept in Simple Words:**

Set Union ($P \cup Q$) merges rows from two compatible tables (removing duplicates), while Cartesian Product ($P \times Q$) pairs every row of $P$ with every row of $Q$ ($|P| \times |Q|$ rows).

**📝 Example PQP Question (Dec 2023 Q1(g)):**

Consider the following relations : (2+3 marks)Relation P:PidPname001abc012xyz014lmn015opq017ssdRelation (Q):PidPname012xyz014lmn016SSS017ssdFind the following :
(i) $P \cup Q$ (Union of P & Q)
(ii) $P \times Q$ (Cartesian product of P & Q)

<div class="q-example-answer">

**✅ Answer:**

Given $P$ (5 tuples) and $Q$ (4 tuples, treating the second table as `Relation Q`):

**(i) $P \cup Q$ (Union — 2 marks):**
Removes duplicate tuples `(012, xyz)`, `(014, lmn)`, `(017, ssd)`, yielding **6 unique tuples**:
- `(001, abc)`, `(012, xyz)`, `(014, lmn)`, `(015, opq)`, `(017, ssd)`, `(016, SSS)`

**(ii) $P \times Q$ (Cartesian Product — 3 marks):**
Pairs every tuple of $P$ (5) with every tuple of $Q$ (4), yielding **$5 \times 4 = 20$ tuples** with schema `(P.Pid, P.Pname, Q.Pid, Q.Pname)`, e.g.:
- `(001, abc, 012, xyz)`, `(001, abc, 014, lmn)`, `(001, abc, 016, SSS)`, `(001, abc, 017, ssd)`
- ... (and similarly 4 pairs for each of `012`, `014`, `015`, `017` in $P$).

</div>

> **🗓️ Asked In Papers:** [Dec 2023 (Q1(g))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore')
