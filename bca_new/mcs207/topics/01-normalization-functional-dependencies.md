# 01. Normalization and Functional Dependencies

> **Syllabus Units:** Block 2 Units 5–6 | **Rank:** #1 | **Frequency Score:** 189.0 marks | **Coverage:** 10/10 (100%) | **Importance:** Very High
> **Coverage:** 14 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q001: Explain Multi-Valued Dependency (MVD), how it differs from Functional Dependency, and how MVDs are used to decompose a relation to 4NF :id=q001

🔴 **Very High Priority** • **5x (30 marks)** • *Theory / Comparison*

**💡 Concept in Simple Words:**

Think of an employee who has 3 independent skills and speaks 2 languages—putting both lists in one table forces 3 × 2 = 6 repetitive rows. That independent multi-value pairing is a Multi-Valued Dependency (MVD), and 4NF fixes it by splitting each independent list into its own table.

**📝 Example PQP Question (Jun 2025 Q3(b)):**

What is Multi-Valued Dependency (MVD)? Explain with the help of an example. Explain how MVDs can be used to decompose a relation to 4NF with the help of an example. (7 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Multi-Valued Dependency (MVD):**
   - In a relation $R(X, Y, Z)$, $X$ multi-determines $Y$ ($X \twoheadrightarrow Y$) if for a single value of $X$, there exists a well-defined set of values for $Y$ that is **independent** of the values of $Z$.
   - Formally: if tuples $(x, y_1, z_1)$ and $(x, y_2, z_2)$ exist in $R$, then $(x, y_1, z_2)$ and $(x, y_2, z_1)$ must also exist in $R$.
   - **Example:** In `Employee(Emp_ID, Skill, Language)`, an employee `E1` has skills `{Java, SQL}` and languages `{English, Hindi}` independently. Thus `Emp_ID ↠ Skill` and `Emp_ID ↠ Language`.
2. **MVD vs. FD:**
   - An FD $X \to Y$ maps each $X$ to **at most one** $Y$ value; an MVD $X \twoheadrightarrow Y$ maps each $X$ to an **independent set** of $Y$ values.
3. **Decomposing to 4NF:**
   - A relation is in **4NF** iff it is in BCNF and for every non-trivial MVD $X \twoheadrightarrow Y$, $X$ is a superkey.
   - Since `Employee(Emp_ID, Skill, Language)` is all-key (BCNF) yet has non-trivial MVDs where `Emp_ID` is not a superkey, it causes Cartesian redundancy ($2 \times 2 = 4$ rows for `E1`).
   - **4NF Decomposition:**
     - `Emp_Skill(Emp_ID, Skill)` — PK: `(Emp_ID, Skill)`
     - `Emp_Lang(Emp_ID, Language)` — PK: `(Emp_ID, Language)`

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q3(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Dec 2023 (Q5(ii))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Dec 2024 (Q3(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Jun 2025 (Q3(b))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Dec 2025 (Q2(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q002: Given a relational schema and functional dependencies, find the candidate/primary key and decompose the relation into 2NF and 3NF :id=q002

🔴 **Very High Priority** • **3x (21 marks)** • *Numerical*

**💡 Concept in Simple Words:**

Think of a Candidate Key as the minimum set of columns that can unlock every other column in the table (via attribute closure $X^+$). Once you find the key, 2NF removes columns that depend on only *part* of a composite key, and 3NF removes chains where one non-key column determines another.

**📝 Example PQP Question (Jun 2022 Q2(a)):**

Consider the relation :
$R=\{A,B,C,D,E,F\}$
and the set of functional dependencies
$A\rightarrow BD$ ; $B\rightarrow E$; $D\rightarrow CF$
(i) What is the key of R ? (3 marks)
(ii) Decompose R into second normal form and third normal form. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

Given $R = \{A, B, C, D, E, F\}$ and $F = \{A \to BD,\; B \to E,\; D \to CF\}$:

**(i) Key of $R$ (3 marks):**
- Compute attribute closure of $A$:
  - $A^+ = \{A\}$
  - Using $A \to BD$: $A^+ = \{A, B, D\}$
  - Using $B \to E$: $A^+ = \{A, B, D, E\}$
  - Using $D \to CF$: $A^+ = \{A, B, C, D, E, F\} = R$
- Since $A$ does not appear on the RHS of any FD, $A$ must be in every candidate key. Thus, **$A$ is the sole candidate (primary) key** of $R$.

**(ii) Decomposition into 2NF and 3NF (5 marks):**
- **2NF Check:** Since the candidate key $A$ is a **single attribute**, there are no proper subsets of the key and hence **no partial dependencies**. Therefore, $R$ is **already in 2NF**.
- **3NF Check:** A relation is in 3NF if no non-prime attribute is transitively dependent on the key. Here, $B \to E$ ($A \to B \to E$) and $D \to CF$ ($A \to D \to CF$) are **transitive dependencies**.
- **Decomposed 3NF Relations:**
  1. $R_1(\underline{A}, B, D)$ — PK: $A$ (with FD $A \to BD$)
  2. $R_2(\underline{B}, E)$ — PK: $B$ (with FD $B \to E$)
  3. $R_3(\underline{D}, C, F)$ — PK: $D$ (with FD $D \to CF$)
- All three relations are lossless-join, dependency-preserving, and in 3NF (and BCNF).

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q4(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2022 (Q2(a))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2025 (Q1(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q003: Explain the desirable properties of relational decomposition (lossless join and dependency preservation) with examples :id=q003

🔴 **Very High Priority** • **3x (18 marks)** • *Theory*

**💡 Concept in Simple Words:**

Splitting one big table into smaller tables must follow two safety rules: joining them back must never invent fake rows (**Lossless Join**), and every business rule should still be checkable inside a single table without expensive joins (**Dependency Preservation**).

**📝 Example PQP Question (Jun 2024 Q1(b)):**

Explain the desirable properties of decomposition of a relation with the help of an example. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

When decomposing a relation $R$ into $R_1, R_2, \dots, R_n$, three desirable properties must hold:

1. **Attribute Preservation:** Every attribute of $R$ must appear in at least one decomposed relation: $\bigcup_{i=1}^n R_i = R$.
2. **Lossless-Join Property:** Joining the decomposed tables must reproduce the exact original relation without spurious (fake) tuples: $R_1 \bowtie R_2 \bowtie \dots \bowtie R_n = R$.
   - *Test for binary decomposition $(R_1, R_2)$:* Either $(R_1 \cap R_2) \to R_1$ or $(R_1 \cap R_2) \to R_2$ must hold in $F^+$.
3. **Dependency Preservation:** Every FD in $F$ must be enforceable within individual decomposed tables without requiring cross-table joins: $(F_1 \cup F_2 \cup \dots \cup F_n)^+ = F^+$.

**Example:**
- Consider `Emp_Dept(Eno, Ename, Dno, Dname)` with `Eno → Ename, Dno` and `Dno → Dname`.
- Decompose into `Emp(Eno, Ename, Dno)` and `Dept(Dno, Dname)`.
- **Lossless:** `Emp ∩ Dept = {Dno}`, which is a key of `Dept` (`Dno → Dname`).
- **Dependency-Preserving:** `Eno → Ename, Dno` is checked in `Emp`, and `Dno → Dname` is checked in `Dept`.

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Jun 2024 (Q1(b))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Jun 2026 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q004: Explain insertion, deletion, and update anomalies in relational database systems with examples :id=q004

🔴 **Very High Priority** • **3x (13 marks)** • *Theory*

**💡 Concept in Simple Words:**

Cramming unrelated facts (like Student + Course) into one table causes three headaches: you can't add a new course without a student (Insertion), deleting the last student erases the course (Deletion), and renaming a course requires editing many rows (Update).

**📝 Example PQP Question (Jun 2026 Q1(h)):**

Describe insertion anomaly and deletion anomaly in database with suitable example for each. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

Anomalies occur when data about two independent entities is stored in a single unnormalized table, e.g., `Student_Course(Sid, Sname, Cid, Cname)`:

1. **Insertion Anomaly:** Inability to insert valid data about one entity because data for another unrelated entity is unavailable.
   - *Example:* A newly introduced course `(CS105, 'AI')` cannot be inserted into `Student_Course` until at least one student enrolls, because `Sid` (part of the primary key) cannot be `NULL`.
2. **Deletion Anomaly:** Unintended loss of valuable data about one entity when deleting a record of another entity.
   - *Example:* If only one student (`S01`) is enrolled in `CS101` and `S01` drops out, deleting `S01`'s row erases all information about course `CS101` (`Cname`).

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q1(e))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Dec 2024 (Q3(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Jun 2026 (Q1(h))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q005: Given a business relational schema and constraints, identify functional dependencies and primary key, explain anomalies, and normalize into 2NF and 3NF :id=q005

🟠 **High Priority** • **2x (32 marks)** • *Long Answer / Numerical*

**💡 Concept in Simple Words:**

In real-world tables like Student or Bank Account, you first spot which column uniquely determines which (FDs), pick the primary key, show how duplicate rows cause anomalies, and then split the table into 2NF and 3NF so each table describes only one entity.

**📝 Example PQP Question (Jun 2023 Q3(a)):**

Consider the following schema:
(Customer_ID, Customer_name, Account_No, Balance, type of account)
The scheme has the following constraints :
• Customer_ID is unique for every customer.
• Account_No is unique for every account.
• A customer can open many accounts.
• An account can belong to only one customer.
Perform the following tasks for the schema above:
(i) List all the FDs in the schema. (4 marks)
(ii) What is the primary key of the schema? (2 marks)
(iii) What are the different anomalies in the relation? Show with the help of example data. (6 marks)
(iv) Normalize the relation to 2NF and then to 3NF. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

Given `R(Customer_ID, Customer_name, Account_No, Balance, type_of_account)`:

**(i) Functional Dependencies (4 marks):**
- `Customer_ID → Customer_name` (each customer ID uniquely identifies one customer name)
- `Account_No → Customer_ID, Balance, type_of_account` (each account belongs to one customer and has one balance and account type)
- By transitivity: `Account_No → Customer_name`

**(ii) Primary Key (2 marks):**
- **`Account_No`** is the primary key, because `Account_No⁺ = {Account_No, Customer_ID, Customer_name, Balance, type_of_account} = R`. (A customer can have many accounts, so `Customer_ID` alone cannot uniquely identify a row.)

**(iii) Anomalies with Example Data (6 marks):**
Suppose Customer `C1` (`Amit`) has two accounts `A101` and `A102`:
- **Update Anomaly:** Changing `Amit`'s name requires updating both rows (`A101` and `A102`); missing one leaves inconsistent data.
- **Insertion Anomaly:** A new customer `C2` (`Neha`) cannot be recorded before opening an account, because `Account_No` (PK) cannot be `NULL`.
- **Deletion Anomaly:** Closing `C1`'s only account deletes `C1`'s customer record completely.

**(iv) Normalization to 2NF and 3NF (5 marks):**
- **2NF:** Since the primary key `Account_No` is a single attribute, no partial dependencies exist—so $R$ is **already in 2NF**.
- **3NF:** Remove the transitive dependency `Account_No → Customer_ID → Customer_name`:
  1. `Customer(Customer_ID, Customer_name)` — PK: `Customer_ID`
  2. `Account(Account_No, Customer_ID, Balance, type_of_account)` — PK: `Account_No`, FK: `Customer_ID`

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q3(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2023 (Q3(a))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore')

---

### Q006: Define Third Normal Form (3NF) and Boyce-Codd Normal Form (BCNF), and explain how trivial and transitive functional dependencies relate to them :id=q006

🟠 **High Priority** • **2x (17 marks)** • *Long Answer / Theory*

**💡 Concept in Simple Words:**

3NF allows a non-superkey to determine a *key* column, whereas BCNF is stricter: **every** determinant of a non-trivial rule must be a superkey. Trivial FDs (like `AB → A`) are always harmless, while transitive FDs (`A → B → C`) violate 3NF.

**📝 Example PQP Question (Jun 2026 Q2(a)):**

Define 3 NF and BCNF. What are trivial functional dependencies and transitive functional dependencies ? How are they related to 3 NF and BCNF? (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Trivial vs. Transitive Functional Dependencies:**
   - **Trivial FD:** $X \to Y$ where $Y \subseteq X$ (always holds, e.g., `{A, B} → A`).
   - **Transitive FD:** $X \to Z$ derived from $X \to Y$ and $Y \to Z$ where $Y$ is not a candidate key and $Z \not\subseteq Y$.
2. **Third Normal Form (3NF):**
   - A relation $R$ is in 3NF iff for every non-trivial FD $X \to A$: **(a)** $X$ is a superkey, **OR** **(b)** $A$ is a prime attribute (part of a candidate key).
   - *Relation to FDs:* 3NF eliminates **transitive dependencies** of non-prime attributes on candidate keys; trivial FDs are ignored.
3. **Boyce-Codd Normal Form (BCNF):**
   - A relation $R$ is in BCNF iff for every non-trivial FD $X \to A$, **$X$ is a superkey**.
   - *Relation to 3NF:* BCNF is strictly stronger than 3NF because it forbids even **prime** attributes from being determined by non-superkeys.
   - *Example:* `Enroll(Student, Subject, Faculty)` with `(Student, Subject) → Faculty` and `Faculty → Subject` is in **3NF** (`Subject` is prime) but **violates BCNF** (`Faculty` is not a superkey).

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q3(b))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Jun 2026 (Q2(a))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q007: Explain First Normal Form (1NF), Second Normal Form (2NF), and Third Normal Form (3NF) with examples of relations :id=q007

🟠 **High Priority** • **2x (16 marks)** • *Long Answer / Theory*

**💡 Concept in Simple Words:**

Normalization cleans a table step by step: **1NF** bans multi-value cells (one value per cell), **2NF** removes partial dependencies on composite keys, and **3NF** removes indirect chains (`Key → X → Y`) between non-key columns.

**📝 Example PQP Question (Dec 2023 Q2(b)):**

Explain 1NF, 2NF and 3NF with the help of appropriate examples. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **First Normal Form (1NF):** Every attribute domain must contain only **atomic (indivisible)** values—no repeating groups or multi-valued cells.
   - *Example:* `Student(Roll, Name, Phones={9810.., 9811..})` violates 1NF; splitting into two atomic rows `(1, 'Ravi', 9810..)` and `(1, 'Ravi', 9811..)` satisfies 1NF.
2. **Second Normal Form (2NF):** Must be in 1NF and have **no partial dependencies** (no non-prime attribute depends on a proper subset of a composite candidate key).
   - *Example:* `Order_Item(OrderID, ItemID, ItemName, Qty)` has PK `(OrderID, ItemID)` and partial FD `ItemID → ItemName`. Split into `Order_Item(OrderID, ItemID, Qty)` and `Item(ItemID, ItemName)`.
3. **Third Normal Form (3NF):** Must be in 2NF and have **no transitive dependencies** (no non-prime attribute depends on another non-prime attribute).
   - *Example:* `Emp(EmpID, Ename, DeptID, DeptName)` has `EmpID → DeptID → DeptName`. Split into `Emp(EmpID, Ename, DeptID)` and `Dept(DeptID, DeptName)`.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q3(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Dec 2023 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore')

---

### Q008: Define Functional Dependency (FD) with an example :id=q008

🟡 **Medium Priority** • **2x (9 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

A Functional Dependency ($X \to Y$) is simply a rule saying: if two rows have the same value for $X$ (like `RollNo`), they *must* have the same value for $Y$ (like `Name`).

**📝 Example PQP Question (Dec 2024 Q5(f)):**

Write short notes on any four of the following: (f) Functional Dependencies (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** In a relation $R$, attribute set $Y$ is **functionally dependent** on attribute set $X$ ($X \to Y$) if whenever two tuples $t_1, t_2 \in R$ agree on $X$ ($t_1[X] = t_2[X]$), they must also agree on $Y$ ($t_1[Y] = t_2[Y]$).
- **Terminology:** $X$ is the **determinant** and $Y$ is the **dependent**.
- **Types:** Trivial ($AB \to A$), Non-trivial ($EmpID \to Name$), Full, Partial, and Transitive FDs.
- **Example:** In `Student(RollNo, Name, Branch)`, `RollNo → Name` holds because each unique `RollNo` determines exactly one `Name`, whereas `Branch → RollNo` does not hold.

</div>

> **🗓️ Asked In Papers:** [Dec 2023 (Q4(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Dec 2024 (Q5(f))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q009: Explain lossless-join decomposition of a relation with an example :id=q009

🟡 **Medium Priority** • **2x (9 marks)** • *Theory*

**💡 Concept in Simple Words:**

Lossless-join decomposition guarantees that when you split a table and join the pieces back together, you get the exact original rows—no missing data and no phantom/fake rows.

**📝 Example PQP Question (Jun 2023 Q3(b)):**

What is meant by lossless join decomposition? Explain with the help of an example. (3 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** A decomposition of $R$ into $(R_1, R_2)$ is **lossless-join** if $R_1 \bowtie R_2 = R$ for every legal instance of $R$ (no spurious tuples are generated and no valid tuples are lost).
- **Condition:** $(R_1 \cap R_2) \to R_1 \in F^+$ **OR** $(R_1 \cap R_2) \to R_2 \in F^+$.
- **Lossy Counterexample:** Decomposing `R(A, B, C)` containing `(1, 2, 3)` and `(4, 2, 5)` into `R1(A, B)` and `R2(B, C)` where `B` is not a key produces extra fake tuples `(1, 2, 5)` and `(4, 2, 3)` upon joining.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q3(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2023 (Q3(b))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore')

---

### Q010: Explain Functional Dependency and the desirable properties of decomposition with examples :id=q010

⚪ **Low Priority** • **1x (7 marks)** • *Theory*

**💡 Concept in Simple Words:**

A Functional Dependency ($X \to Y$) captures which attributes uniquely determine others, and a good decomposition splits tables without losing attributes, creating fake rows (lossless), or breaking constraints (dependency preservation).

**📝 Example PQP Question (Jun 2025 Q3(a)):**

What is Functional Dependency ? Explain with the help of an example. Explain the desirable properties of decomposition with the example. (7 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Functional Dependency ($X \to Y$):** A constraint stating that for any two tuples in $R$, equal $X$ values imply equal $Y$ values (e.g., in `Student(Sid, Sname, Did, Dname)`, `Sid → Sname, Did` and `Did → Dname`).
- **Desirable Decomposition Properties:**
  1. **Attribute Preservation:** $\bigcup R_i = R$.
  2. **Lossless Join:** $(R_1 \cap R_2) \to R_1$ or $R_2$ holds so $R_1 \bowtie R_2 = R$.
  3. **Dependency Preservation:** $(F_1 \cup F_2)^+ = F^+$.
- **Example:** Splitting `Student_Dept(Sid, Sname, Did, Dname)` on `Did → Dname` into `Student(Sid, Sname, Did)` and `Dept(Did, Dname)` preserves all attributes, guarantees lossless join (`Student ∩ Dept = Did`, key of `Dept`), and preserves both FDs.

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q3(a))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q011: Explain the rules of data normalization :id=q011

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer / Theory*

**💡 Concept in Simple Words:**

Data normalization is a step-by-step checklist (1NF → 2NF → 3NF → BCNF → 4NF) where each level eliminates a specific kind of redundancy while keeping joins lossless.

**📝 Example PQP Question (Jun 2026 Q2(c)):**

Explain the rules of data normalization. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Progressive Normal Forms:** Normalization proceeds in stages (`1NF → 2NF → 3NF → BCNF → 4NF → 5NF`), where each higher normal form satisfies all lower ones.
2. **Core Rules:**
   - **1NF:** Eliminate repeating groups; every cell must hold a single atomic value.
   - **2NF:** Eliminate partial dependencies on proper subsets of composite keys.
   - **3NF:** Eliminate transitive dependencies among non-prime attributes.
   - **BCNF:** Every determinant of a non-trivial FD must be a superkey.
   - **4NF:** Eliminate non-trivial Multi-Valued Dependencies ($X \twoheadrightarrow Y$) where $X$ is not a superkey.
3. **Invariants:** Every decomposition must be **lossless-join** and (up to 3NF, always) **dependency-preserving**.

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q2(c))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q012: Define Third Normal Form (3NF) with an example :id=q012

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

A table is in 3NF if it is already in 2NF and no non-key column indirectly determines another non-key column (no transitive chains like `EmpID → DeptID → DeptLoc`).

**📝 Example PQP Question (Dec 2025 Q2(b)):**

Define the third-normal form with the help of an example. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** A relation $R$ is in **Third Normal Form (3NF)** iff:
  1. $R$ is in **2NF**, and
  2. No non-prime attribute is **transitively dependent** on any candidate key (equivalently, for every non-trivial FD $X \to A$, $X$ is a superkey or $A$ is prime).
- **Example:** `Employee(EmpID, EmpName, DeptID, DeptLoc)` has PK `EmpID` and FDs `EmpID → DeptID` and `DeptID → DeptLoc` (transitive dependency). Decomposing into `Emp(EmpID, EmpName, DeptID)` and `Dept(DeptID, DeptLoc)` achieves 3NF.

</div>

> **🗓️ Asked In Papers:** [Dec 2025 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q013: Explain Second Normal Form (2NF) :id=q013

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

2NF only matters when a table has a multi-column (composite) primary key: every non-key column must depend on the *whole* key, not just half of it.

**📝 Example PQP Question (Jun 2024 Q5(ii)):**

Write short notes on the following: (ii) Second normal form (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** A relation $R$ is in **Second Normal Form (2NF)** iff it is in 1NF and every non-prime attribute is **fully functionally dependent** on every candidate key (no partial dependencies).
- **When It Applies:** Partial dependency only occurs when a candidate key is **composite** (2 or more attributes).
- **Example:** `Order_Item(OrderID, ItemID, ItemName, Qty)` has PK `(OrderID, ItemID)` and partial FD `ItemID → ItemName`. Decomposing into `Order_Item(OrderID, ItemID, Qty)` and `Item(ItemID, ItemName)` brings both tables into 2NF.

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q5(ii))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore')

---

### Q014: Define First Normal Form (1NF) in the context of relational database management systems :id=q014

⚪ **Low Priority** • **1x (2 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

1NF is the most basic rule of relational tables: every cell must hold a single, indivisible (atomic) value—no lists or nested tables inside a cell.

**📝 Example PQP Question (Dec 2021 Q1(e)):**

Define the first normal form in the context of relational database management system. (2 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** A relation $R$ is in **First Normal Form (1NF)** if every attribute domain contains only **atomic (indivisible)** values—no nested relations, arrays, or multi-valued attributes.
- **Example:** Replacing a multi-valued column `Courses = {MCS-206, MCS-207}` for student `S01` with two atomic rows `(S01, MCS-206)` and `(S01, MCS-207)` satisfies 1NF.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q1(e))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore')
