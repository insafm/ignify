# 01. Normalization and Functional Dependencies

> **Syllabus Units:** Block 2 Units 5–6 | **Rank:** #1 | **Frequency Score:** 189.0 marks | **Coverage:** 10/10 (100%) | **Importance:** Very High
> **Coverage:** 14 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q001: Explain Multi-Valued Dependency (MVD), how it differs from Functional Dependency, and how MVDs are used to decompose a relation to 4NF :id=q001

🔴 **Very High Priority** • **5x (30 marks)** • *Theory / Comparison*

**💡 Concept in Simple Words:**

Definition of MVD ($X \twoheadrightarrow Y$): In relation $R(X, Y, Z)$, $X$ multi-determines $Y$ if for a single value of $X$, there exists a well-defined set of values for $Y$ that is independent of the values of $Z$ (if $(x, y_1, z_1), (x, y_2, z_2) \in R$, then $(x, y_1, z_2), (x, y_2, z_1) \in R$).
- **MVD vs. FD:** An FD $X \rightarrow Y$ maps each $X$ to at most one $Y$ value (equality-generating, causes redundancy in 2NF/3NF/BCNF), whereas an MVD $X \twoheadrightarrow Y$ maps each $X$ to an independent set of $Y$ values (tuple-generating, causes Cartesian redundancy even in BCNF). Every FD is a special case of MVD, but not vice versa.
- **Fourth Normal Form (4NF):** A relation is in 4NF if it is in BCNF and for every non-trivial MVD $X \twoheadrightarrow Y$, $X$ is a superkey.
- **Decomposition Example:** Employee(Emp_ID, Skill, Language) where Emp_ID $\twoheadrightarrow$ Skill and Emp_ID $\twoheadrightarrow$ Language (an all-key BCNF relation with Cartesian pairs) decomposes into Emp_Skill(Emp_ID, Skill) and Emp_Lang(Emp_ID, Language).

**📝 Example PQP Question (Jun 2025 Q3(b)):**

What is Multi-Valued Dependency (MVD)? Explain with the help of an example. Explain how MVDs can be used to decompose a relation to 4NF with the help of an example. (7 marks)

<div class="q-example-answer">

**✅ Answer:**

Definition of MVD ($X \twoheadrightarrow Y$): In relation $R(X, Y, Z)$, $X$ multi-determines $Y$ if for a single value of $X$, there exists a well-defined set of values for $Y$ that is independent of the values of $Z$ (if $(x, y_1, z_1), (x, y_2, z_2) \in R$, then $(x, y_1, z_2), (x, y_2, z_1) \in R$).
- **MVD vs. FD:** An FD $X \rightarrow Y$ maps each $X$ to at most one $Y$ value (equality-generating, causes redundancy in 2NF/3NF/BCNF), whereas an MVD $X \twoheadrightarrow Y$ maps each $X$ to an independent set of $Y$ values (tuple-generating, causes Cartesian redundancy even in BCNF). Every FD is a special case of MVD, but not vice versa.
- **Fourth Normal Form (4NF):** A relation is in 4NF if it is in BCNF and for every non-trivial MVD $X \twoheadrightarrow Y$, $X$ is a superkey.
- **Decomposition Example:** Employee(Emp_ID, Skill, Language) where Emp_ID $\twoheadrightarrow$ Skill and Emp_ID $\twoheadrightarrow$ Language (an all-key BCNF relation with Cartesian pairs) decomposes into Emp_Skill(Emp_ID, Skill) and Emp_Lang(Emp_ID, Language).

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q3(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Dec 2023 (Q5(ii))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Dec 2024 (Q3(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Jun 2025 (Q3(b))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Dec 2025 (Q2(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q002: Given a relational schema and functional dependencies, find the candidate/primary key and decompose the relation into 2NF and 3NF :id=q002

🔴 **Very High Priority** • **3x (21 marks)** • *Numerical*

**💡 Concept in Simple Words:**

Step 1 — Attribute Closure ($X^+$) for Candidate Key: Compute closure using Armstrong's axioms. For Jun 2022 Q2(a): $A \rightarrow BD$, $B \rightarrow E$, $D \rightarrow CF \implies A^+ = \{A,B,C,D,E,F\}$, so Key = $A$. Similarly, for Dec 2021 Q4(c): $A^+ = \{A,B,C,D,E\}$, Key = $A$; for Dec 2025 Q1(c): (Enrolmentno, coursecode) is the candidate key.
- **Step 2 — 2NF Check (Remove Partial Dependencies):** A non-prime attribute must not depend on a proper subset of a candidate key. Single-attribute key $A$ (Jun 2022, Dec 2021) means $R$ is already in 2NF. For Dec 2025 Q1(c) (enrolmentno → name, coursecode → coursename), decompose into Student(Enrolmentno, name), Course(coursecode, coursename), and Grade(Enrolmentno, coursecode, grade) (noting that the printed third FD enrolmentno, coursename → grade uses coursename rather than coursecode, though coursecode → coursename implies (Enrolmentno, coursecode) → grade).
- **Step 3 — 3NF Check (Remove Transitive Dependencies):** For Jun 2022 Q2(a), $B \rightarrow E$ and $D \rightarrow CF$ are transitive dependencies ($A \rightarrow B \rightarrow E$ and $A \rightarrow D \rightarrow CF$), so decompose into $R_1(A,B,D)$ (PK: $A$), $R_2(B,E)$ (PK: $B$), and $R_3(D,C,F)$ (PK: $D$). For Dec 2021 Q4(c), decompose into $R_1(A,B,C)$, $R_2(B,E)$, and $R_3(C,D)$.

**📝 Example PQP Question (Jun 2022 Q2(a)):**

Consider the relation :
$R=\{A,B,C,D,E,F\}$
and the set of functional dependencies
$A\rightarrow BD$ ; $B\rightarrow E$; $D\rightarrow CF$
(i) What is the key of R ? (3 marks)
(ii) Decompose R into second normal form and third normal form. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

Step 1 — Attribute Closure ($X^+$) for Candidate Key: Compute closure using Armstrong's axioms. For Jun 2022 Q2(a): $A \rightarrow BD$, $B \rightarrow E$, $D \rightarrow CF \implies A^+ = \{A,B,C,D,E,F\}$, so Key = $A$. Similarly, for Dec 2021 Q4(c): $A^+ = \{A,B,C,D,E\}$, Key = $A$; for Dec 2025 Q1(c): (Enrolmentno, coursecode) is the candidate key.
- **Step 2 — 2NF Check (Remove Partial Dependencies):** A non-prime attribute must not depend on a proper subset of a candidate key. Single-attribute key $A$ (Jun 2022, Dec 2021) means $R$ is already in 2NF. For Dec 2025 Q1(c) (enrolmentno → name, coursecode → coursename), decompose into Student(Enrolmentno, name), Course(coursecode, coursename), and Grade(Enrolmentno, coursecode, grade) (noting that the printed third FD enrolmentno, coursename → grade uses coursename rather than coursecode, though coursecode → coursename implies (Enrolmentno, coursecode) → grade).
- **Step 3 — 3NF Check (Remove Transitive Dependencies):** For Jun 2022 Q2(a), $B \rightarrow E$ and $D \rightarrow CF$ are transitive dependencies ($A \rightarrow B \rightarrow E$ and $A \rightarrow D \rightarrow CF$), so decompose into $R_1(A,B,D)$ (PK: $A$), $R_2(B,E)$ (PK: $B$), and $R_3(D,C,F)$ (PK: $D$). For Dec 2021 Q4(c), decompose into $R_1(A,B,C)$, $R_2(B,E)$, and $R_3(C,D)$.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q4(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2022 (Q2(a))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2025 (Q1(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q003: Explain the desirable properties of relational decomposition (lossless join and dependency preservation) with examples :id=q003

🔴 **Very High Priority** • **3x (18 marks)** • *Theory*

**💡 Concept in Simple Words:**

- **Lossless-Join Property:** Decomposing $R$ into $R_1, R_2$ must guarantee $R_1 \bowtie R_2 = R$ without generating spurious (fake) tuples. Sufficient condition: $(R_1 \cap R_2) \rightarrow R_1$ or $(R_1 \cap R_2) \rightarrow R_2$ must hold in $F^+$ (the common attribute must be a superkey of at least one sub-relation).
- **Dependency-Preserving Property:** Every FD in $F$ should either be directly testable within one decomposed table $R_i$ or logically implied by $(F_1 \cup F_2 \cup \dots \cup F_n)^+ = F^+$, avoiding expensive cross-table joins to enforce constraints.
- **Attribute Preservation:** Every attribute of $R$ must appear in at least one $R_i$ ($\bigcup R_i = R$).
- **Example:** Emp_Dept(Eno, Ename, Dno, Dname) with Eno → Ename, Dno and Dno → Dname decomposed into Emp(Eno, Ename, Dno) and Dept(Dno, Dname) is both lossless (Emp ∩ Dept = Dno, key of Dept) and dependency-preserving.

**📝 Example PQP Question (Jun 2024 Q1(b)):**

Explain the desirable properties of decomposition of a relation with the help of an example. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Lossless-Join Property:** Decomposing $R$ into $R_1, R_2$ must guarantee $R_1 \bowtie R_2 = R$ without generating spurious (fake) tuples. Sufficient condition: $(R_1 \cap R_2) \rightarrow R_1$ or $(R_1 \cap R_2) \rightarrow R_2$ must hold in $F^+$ (the common attribute must be a superkey of at least one sub-relation).
- **Dependency-Preserving Property:** Every FD in $F$ should either be directly testable within one decomposed table $R_i$ or logically implied by $(F_1 \cup F_2 \cup \dots \cup F_n)^+ = F^+$, avoiding expensive cross-table joins to enforce constraints.
- **Attribute Preservation:** Every attribute of $R$ must appear in at least one $R_i$ ($\bigcup R_i = R$).
- **Example:** Emp_Dept(Eno, Ename, Dno, Dname) with Eno → Ename, Dno and Dno → Dname decomposed into Emp(Eno, Ename, Dno) and Dept(Dno, Dname) is both lossless (Emp ∩ Dept = Dno, key of Dept) and dependency-preserving.

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Jun 2024 (Q1(b))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Jun 2026 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q004: Explain insertion, deletion, and update anomalies in relational database systems with examples :id=q004

🔴 **Very High Priority** • **3x (13 marks)** • *Theory*

**💡 Concept in Simple Words:**

- **Root Cause:** Storing facts about multiple independent entities in a single unnormalized table (redundant repeating data).
- **Insertion Anomaly:** Inability to insert valid data about one entity because data for another unrelated entity is unavailable (e.g., in Student_Course(Sid, Sname, Cid, Cname), a newly created course cannot be added until at least one student enrolls, since Sid cannot be NULL).
- **Deletion Anomaly:** Unintended loss of valuable data when deleting an unrelated record (e.g., deleting the only student enrolled in CS101 erases all information about CS101).
- **Update (Modification) Anomaly:** Updating a redundant fact (e.g., changing Cname for CS101) requires modifying multiple rows; missing even one row leaves the database in an inconsistent state.

**📝 Example PQP Question (Jun 2026 Q1(h)):**

Describe insertion anomaly and deletion anomaly in database with suitable example for each. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Root Cause:** Storing facts about multiple independent entities in a single unnormalized table (redundant repeating data).
- **Insertion Anomaly:** Inability to insert valid data about one entity because data for another unrelated entity is unavailable (e.g., in Student_Course(Sid, Sname, Cid, Cname), a newly created course cannot be added until at least one student enrolls, since Sid cannot be NULL).
- **Deletion Anomaly:** Unintended loss of valuable data when deleting an unrelated record (e.g., deleting the only student enrolled in CS101 erases all information about CS101).
- **Update (Modification) Anomaly:** Updating a redundant fact (e.g., changing Cname for CS101) requires modifying multiple rows; missing even one row leaves the database in an inconsistent state.

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q1(e))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Dec 2024 (Q3(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Jun 2026 (Q1(h))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q005: Given a business relational schema and constraints, identify functional dependencies and primary key, explain anomalies, and normalize into 2NF and 3NF :id=q005

🟠 **High Priority** • **2x (32 marks)** • *Long Answer / Numerical*

**💡 Concept in Simple Words:**

- **Bank Schema (Jun 2023 Q3(a)):** R(Customer_ID, Customer_name, Account_No, Balance, type_of_account) has FDs Customer_ID → Customer_name and Account_No → Customer_ID, Balance, type_of_account.
- **Bank Primary Key & Anomalies:** Account_No is the primary key (since an account belongs to only one customer, while a customer can have many accounts). Redundant Customer_name across accounts causes update anomalies; a customer cannot be recorded without an account (insertion anomaly); deleting a customer's last account deletes customer details (deletion anomaly).
- **Bank 2NF & 3NF Normalization:** Already in 2NF (single-attribute PK Account_No). Removing transitive dependency Account_No → Customer_ID → Customer_name yields 3NF: Customer(Customer_ID, Customer_name) and Account(Account_No, Customer_ID, Balance, type_of_account).
- **Student Schema (Dec 2022 Q3(a)):** Student(student_id, name, coursecode, coursename, marks) has FDs student_id → name, coursecode → coursename, (student_id, coursecode) → marks, composite PK (student_id, coursecode), and normalizes into 2NF/3NF as Student(student_id, name), Course(coursecode, coursename), and Enrollment(student_id, coursecode, marks).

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

- **Bank Schema (Jun 2023 Q3(a)):** R(Customer_ID, Customer_name, Account_No, Balance, type_of_account) has FDs Customer_ID → Customer_name and Account_No → Customer_ID, Balance, type_of_account.
- **Bank Primary Key & Anomalies:** Account_No is the primary key (since an account belongs to only one customer, while a customer can have many accounts). Redundant Customer_name across accounts causes update anomalies; a customer cannot be recorded without an account (insertion anomaly); deleting a customer's last account deletes customer details (deletion anomaly).
- **Bank 2NF & 3NF Normalization:** Already in 2NF (single-attribute PK Account_No). Removing transitive dependency Account_No → Customer_ID → Customer_name yields 3NF: Customer(Customer_ID, Customer_name) and Account(Account_No, Customer_ID, Balance, type_of_account).
- **Student Schema (Dec 2022 Q3(a)):** Student(student_id, name, coursecode, coursename, marks) has FDs student_id → name, coursecode → coursename, (student_id, coursecode) → marks, composite PK (student_id, coursecode), and normalizes into 2NF/3NF as Student(student_id, name), Course(coursecode, coursename), and Enrollment(student_id, coursecode, marks).

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q3(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2023 (Q3(a))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore')

---

### Q006: Define Third Normal Form (3NF) and Boyce-Codd Normal Form (BCNF), and explain how trivial and transitive functional dependencies relate to them :id=q006

🟠 **High Priority** • **2x (17 marks)** • *Long Answer / Theory*

**💡 Concept in Simple Words:**

- **Trivial vs. Transitive FD:** A trivial FD is $X \rightarrow Y$ where $Y \subseteq X$ (always holds, e.g., $\{A,B\} \rightarrow A$). A transitive FD is $X \rightarrow Z$ via $X \rightarrow Y$ and $Y \rightarrow Z$ where $Y$ is not a candidate key and $Z \not\subseteq Y$.3NF Definition: For every non-trivial FD $X \rightarrow A$, either (1) $X$ is a superkey, OR (2) $A$ is a prime attribute (part of some candidate key). 3NF eliminates transitive dependencies of non-prime attributes.
- **BCNF Definition:** For every non-trivial FD $X \rightarrow A$, $X$ must be a superkey (strictly stronger than 3NF because it also forbids prime attributes being determined by non-superkeys).
- **Example Separating 3NF and BCNF:** Enroll(Student, Subject, Faculty) where (Student, Subject) → Faculty and Faculty → Subject (each faculty teaches one subject). It satisfies 3NF (Subject is prime) but violates BCNF (Faculty is not a superkey).

**📝 Example PQP Question (Jun 2026 Q2(a)):**

Define 3 NF and BCNF. What are trivial functional dependencies and transitive functional dependencies ? How are they related to 3 NF and BCNF? (10 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Trivial vs. Transitive FD:** A trivial FD is $X \rightarrow Y$ where $Y \subseteq X$ (always holds, e.g., $\{A,B\} \rightarrow A$). A transitive FD is $X \rightarrow Z$ via $X \rightarrow Y$ and $Y \rightarrow Z$ where $Y$ is not a candidate key and $Z \not\subseteq Y$.3NF Definition: For every non-trivial FD $X \rightarrow A$, either (1) $X$ is a superkey, OR (2) $A$ is a prime attribute (part of some candidate key). 3NF eliminates transitive dependencies of non-prime attributes.
- **BCNF Definition:** For every non-trivial FD $X \rightarrow A$, $X$ must be a superkey (strictly stronger than 3NF because it also forbids prime attributes being determined by non-superkeys).
- **Example Separating 3NF and BCNF:** Enroll(Student, Subject, Faculty) where (Student, Subject) → Faculty and Faculty → Subject (each faculty teaches one subject). It satisfies 3NF (Subject is prime) but violates BCNF (Faculty is not a superkey).

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q3(b))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Jun 2026 (Q2(a))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q007: Explain First Normal Form (1NF), Second Normal Form (2NF), and Third Normal Form (3NF) with examples of relations :id=q007

🟠 **High Priority** • **2x (16 marks)** • *Long Answer / Theory*

**💡 Concept in Simple Words:**

1NF: Every attribute domain contains only atomic (indivisible) values—no repeating groups or multi-valued cells (e.g., splitting Phone_Nos {9810..., 9811...} into separate rows).2NF: Must be in 1NF and contain no partial dependencies (every non-prime attribute is fully functionally dependent on the entire primary key, not on a proper subset of a composite key).3NF: Must be in 2NF and contain no transitive dependencies (no non-prime attribute depends on another non-prime attribute, e.g., Emp_ID → Dept_ID → Dept_Name split into Emp(Emp_ID, Dept_ID) and Dept(Dept_ID, Dept_Name)).

**📝 Example PQP Question (Dec 2023 Q2(b)):**

Explain 1NF, 2NF and 3NF with the help of appropriate examples. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1NF: Every attribute domain contains only atomic (indivisible) values—no repeating groups or multi-valued cells (e.g., splitting Phone_Nos {9810..., 9811...} into separate rows).2NF: Must be in 1NF and contain no partial dependencies (every non-prime attribute is fully functionally dependent on the entire primary key, not on a proper subset of a composite key).3NF: Must be in 2NF and contain no transitive dependencies (no non-prime attribute depends on another non-prime attribute, e.g., Emp_ID → Dept_ID → Dept_Name split into Emp(Emp_ID, Dept_ID) and Dept(Dept_ID, Dept_Name)).

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q3(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Dec 2023 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore')

---

### Q008: Define Functional Dependency (FD) with an example :id=q008

🟡 **Medium Priority** • **2x (9 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Definition:** In a relation $R$, attribute set $Y$ is functionally dependent on $X$ ($X \rightarrow Y$) if whenever two tuples $t_1, t_2 \in R$ agree on $X$ ($t_1[X] = t_2[X]$), they must also agree on $Y$ ($t_1[Y] = t_2[Y]$).
- **Notation & Types:** $X$ is the determinant and $Y$ is the dependent; FDs include trivial ($AB \rightarrow A$), non-trivial ($EmpID \rightarrow EmpName$), full, partial, and transitive dependencies.
- **Example:** In Student(RollNo, Name, Branch), RollNo → Name holds because each unique RollNo determines exactly one Name, whereas Branch → RollNo does not hold (many students share a branch).

**📝 Example PQP Question (Dec 2024 Q5(f)):**

Write short notes on any four of the following: (f) Functional Dependencies (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** In a relation $R$, attribute set $Y$ is functionally dependent on $X$ ($X \rightarrow Y$) if whenever two tuples $t_1, t_2 \in R$ agree on $X$ ($t_1[X] = t_2[X]$), they must also agree on $Y$ ($t_1[Y] = t_2[Y]$).
- **Notation & Types:** $X$ is the determinant and $Y$ is the dependent; FDs include trivial ($AB \rightarrow A$), non-trivial ($EmpID \rightarrow EmpName$), full, partial, and transitive dependencies.
- **Example:** In Student(RollNo, Name, Branch), RollNo → Name holds because each unique RollNo determines exactly one Name, whereas Branch → RollNo does not hold (many students share a branch).

</div>

> **🗓️ Asked In Papers:** [Dec 2023 (Q4(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Dec 2024 (Q5(f))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q009: Explain lossless-join decomposition of a relation with an example :id=q009

🟡 **Medium Priority** • **2x (9 marks)** • *Theory*

**💡 Concept in Simple Words:**

- **Definition:** A decomposition of $R$ into $R_1, R_2$ is lossless if $R_1 \bowtie R_2 = R$ for all legal instances of $R$ (no spurious tuples created and no valid tuples lost).
- **Mathematical Test:** For binary decomposition $(R_1, R_2)$ under FD set $F$, it is lossless iff $(R_1 \cap R_2) \rightarrow R_1 \in F^+$ OR $(R_1 \cap R_2) \rightarrow R_2 \in F^+$.
- **Lossy Counterexample:** Decomposing R(A, B, C) with tuples (1, 2, 3) and (4, 2, 5) into R1(A, B) and R2(B, C) where B is NOT a key produces extra fake tuples (1, 2, 5) and (4, 2, 3) upon joining.

**📝 Example PQP Question (Jun 2023 Q3(b)):**

What is meant by lossless join decomposition? Explain with the help of an example. (3 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** A decomposition of $R$ into $R_1, R_2$ is lossless if $R_1 \bowtie R_2 = R$ for all legal instances of $R$ (no spurious tuples created and no valid tuples lost).
- **Mathematical Test:** For binary decomposition $(R_1, R_2)$ under FD set $F$, it is lossless iff $(R_1 \cap R_2) \rightarrow R_1 \in F^+$ OR $(R_1 \cap R_2) \rightarrow R_2 \in F^+$.
- **Lossy Counterexample:** Decomposing R(A, B, C) with tuples (1, 2, 3) and (4, 2, 5) into R1(A, B) and R2(B, C) where B is NOT a key produces extra fake tuples (1, 2, 5) and (4, 2, 3) upon joining.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q3(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2023 (Q3(b))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore')

---

### Q010: Explain Functional Dependency and the desirable properties of decomposition with examples :id=q010

⚪ **Low Priority** • **1x (7 marks)** • *Theory*

**💡 Concept in Simple Words:**

- **Functional Dependency:** Constraint $X \rightarrow Y$ specifying that values of $X$ uniquely determine values of $Y$ across all valid relation states (e.g., Account_No → Balance).
- **Desirable Decomposition Properties:** (1) Attribute Preservation ($\bigcup R_i = R$), (2) Lossless Join ($R_1 \bowtie R_2 = R$, checked via $(R_1 \cap R_2) \rightarrow R_1$ or $R_2$), and (3) Dependency Preservation (all FDs remain enforceable within individual tables without cross-table joins).
- **Combined Example:** Splitting Student_Dept(Sid, Sname, Did, Dname) on Did → Dname into Student(Sid, Sname, Did) and Dept(Did, Dname) preserves both data and FDs cleanly.

**📝 Example PQP Question (Jun 2025 Q3(a)):**

What is Functional Dependency ? Explain with the help of an example. Explain the desirable properties of decomposition with the example. (7 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Functional Dependency:** Constraint $X \rightarrow Y$ specifying that values of $X$ uniquely determine values of $Y$ across all valid relation states (e.g., Account_No → Balance).
- **Desirable Decomposition Properties:** (1) Attribute Preservation ($\bigcup R_i = R$), (2) Lossless Join ($R_1 \bowtie R_2 = R$, checked via $(R_1 \cap R_2) \rightarrow R_1$ or $R_2$), and (3) Dependency Preservation (all FDs remain enforceable within individual tables without cross-table joins).
- **Combined Example:** Splitting Student_Dept(Sid, Sname, Did, Dname) on Did → Dname into Student(Sid, Sname, Did) and Dept(Did, Dname) preserves both data and FDs cleanly.

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q3(a))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q011: Explain the rules of data normalization :id=q011

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer / Theory*

**💡 Concept in Simple Words:**

- **Progressive Decomposition Rule:** Normalization proceeds stepwise (1NF → 2NF → 3NF → BCNF → 4NF → 5NF), where each higher normal form strictly satisfies all lower normal forms.
- **Core Rules per Stage:** (1) 1NF: Eliminate repeating groups/non-atomic values and assign a primary key; (2) 2NF: Eliminate partial dependencies on composite keys; (3) 3NF: Eliminate transitive dependencies among non-key attributes; (4) BCNF: Ensure every determinant of a non-trivial FD is a superkey; (5) 4NF: Eliminate independent multi-valued dependencies.
- **Structural Invariants:** Every normalization step must preserve lossless join and, wherever possible (always achievable up to 3NF), dependency preservation.

**📝 Example PQP Question (Jun 2026 Q2(c)):**

Explain the rules of data normalization. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Progressive Decomposition Rule:** Normalization proceeds stepwise (1NF → 2NF → 3NF → BCNF → 4NF → 5NF), where each higher normal form strictly satisfies all lower normal forms.
- **Core Rules per Stage:** (1) 1NF: Eliminate repeating groups/non-atomic values and assign a primary key; (2) 2NF: Eliminate partial dependencies on composite keys; (3) 3NF: Eliminate transitive dependencies among non-key attributes; (4) BCNF: Ensure every determinant of a non-trivial FD is a superkey; (5) 4NF: Eliminate independent multi-valued dependencies.
- **Structural Invariants:** Every normalization step must preserve lossless join and, wherever possible (always achievable up to 3NF), dependency preservation.

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q2(c))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q012: Define Third Normal Form (3NF) with an example :id=q012

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Conditions:** A relation $R$ is in 3NF iff (1) $R$ is in 2NF, and (2) no non-prime attribute is transitively dependent on any candidate key (equivalently, for every non-trivial FD $X \rightarrow A$, $X$ is a superkey or $A$ is prime).
- **Example:** Employee(EmpID, EmpName, DeptID, DeptLoc) has EmpID → DeptID and DeptID → DeptLoc (transitive dependency). Decomposing into Emp(EmpID, EmpName, DeptID) and Dept(DeptID, DeptLoc) achieves 3NF.

**📝 Example PQP Question (Dec 2025 Q2(b)):**

Define the third-normal form with the help of an example. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Conditions:** A relation $R$ is in 3NF iff (1) $R$ is in 2NF, and (2) no non-prime attribute is transitively dependent on any candidate key (equivalently, for every non-trivial FD $X \rightarrow A$, $X$ is a superkey or $A$ is prime).
- **Example:** Employee(EmpID, EmpName, DeptID, DeptLoc) has EmpID → DeptID and DeptID → DeptLoc (transitive dependency). Decomposing into Emp(EmpID, EmpName, DeptID) and Dept(DeptID, DeptLoc) achieves 3NF.

</div>

> **🗓️ Asked In Papers:** [Dec 2025 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q013: Explain Second Normal Form (2NF) :id=q013

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Definition:** A relation is in 2NF iff it is in 1NF and every non-prime attribute is fully functionally dependent on every candidate key (no partial dependencies).
- **When Partial Dependency Occurs:** Only possible when a candidate key is composite (2 or more attributes).
- **Example:** Order_Item(OrderID, ItemID, ItemName, Qty) has PK (OrderID, ItemID) and partial FD ItemID → ItemName. Splitting into Order_Item(OrderID, ItemID, Qty) and Item(ItemID, ItemName) brings both tables into 2NF.

**📝 Example PQP Question (Jun 2024 Q5(ii)):**

Write short notes on the following: (ii) Second normal form (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** A relation is in 2NF iff it is in 1NF and every non-prime attribute is fully functionally dependent on every candidate key (no partial dependencies).
- **When Partial Dependency Occurs:** Only possible when a candidate key is composite (2 or more attributes).
- **Example:** Order_Item(OrderID, ItemID, ItemName, Qty) has PK (OrderID, ItemID) and partial FD ItemID → ItemName. Splitting into Order_Item(OrderID, ItemID, Qty) and Item(ItemID, ItemName) brings both tables into 2NF.

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q5(ii))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore')

---

### Q014: Define First Normal Form (1NF) in the context of relational database management systems :id=q014

⚪ **Low Priority** • **1x (2 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Core Rule:** A relation is in 1NF if every attribute takes only single, atomic (indivisible) values from its domain—no nested tables, arrays, or multi-valued attributes.
- **Example:** Replacing a multi-valued column Course_Codes = {MCS-206, MCS-207} for student S01 with two atomic tuples (S01, MCS-206) and (S01, MCS-207).

**📝 Example PQP Question (Dec 2021 Q1(e)):**

Define the first normal form in the context of relational database management system. (2 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Core Rule:** A relation is in 1NF if every attribute takes only single, atomic (indivisible) values from its domain—no nested tables, arrays, or multi-valued attributes.
- **Example:** Replacing a multi-valued column Course_Codes = {MCS-206, MCS-207} for student S01 with two atomic tuples (S01, MCS-206) and (S01, MCS-207).

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q1(e))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore')
