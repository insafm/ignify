# 09. Relational Model and Algebra

> **Syllabus Units:** Block 1 Unit 2 | **Rank:** #9 | **Frequency Score:** 86.0 marks | **Coverage:** 9/10 (90%) | **Importance:** Medium
> **Coverage:** 7 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q080: Explain relational algebra operations (Selection, Projection, Cartesian Product, Union, Set Difference, Join/Theta Join) with examples :id=q080

🔴 **Very High Priority** • **5x (34 marks)** • *Long Answer / Theory*

**💡 Concept in Simple Words:**

- **Need for Relational Algebra (Jun 2026 Q1(d)):** Procedural query language defining exact step-by-step operations on relations to compute query answers and algebraic equivalences for query optimization.Selection ($\sigma_c(R)$): Filters horizontal rows satisfying predicate $c$ (e.g., $\sigma_{\text{Marks}>80}(\text{Student})$).Projection ($\pi_{A_1, A_2}(R)$): Extracts vertical columns and removes duplicate rows.Union ($R \cup S$) & Set Difference ($R - S$): Binary set operations requiring union-compatibility (same arity and compatible column domains).Cartesian Product ($R \times S$): Pairs every tuple of $R$ with every tuple of $S$ ($|R| \times |S|$ rows).Join ($R \bowtie S$) & Theta Join ($R \bowtie_\theta S$): Combines $\sigma_\theta(R \times S)$ to match related tuples across tables (Natural Join equates identically named columns).

**📝 Example PQP Question (Jun 2024 Q1(e)):**

Explain the following basic relational operations with the help of an appropriate examples for each :
(i) SELECTION
(ii) PROJECTION
(iii) CARTESIAN PRODUCT
(iv) JOIN (10 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Need for Relational Algebra (Jun 2026 Q1(d)):** Procedural query language defining exact step-by-step operations on relations to compute query answers and algebraic equivalences for query optimization.Selection ($\sigma_c(R)$): Filters horizontal rows satisfying predicate $c$ (e.g., $\sigma_{\text{Marks}>80}(\text{Student})$).Projection ($\pi_{A_1, A_2}(R)$): Extracts vertical columns and removes duplicate rows.Union ($R \cup S$) & Set Difference ($R - S$): Binary set operations requiring union-compatibility (same arity and compatible column domains).Cartesian Product ($R \times S$): Pairs every tuple of $R$ with every tuple of $S$ ($|R| \times |S|$ rows).Join ($R \bowtie S$) & Theta Join ($R \bowtie_\theta S$): Combines $\sigma_\theta(R \times S)$ to match related tuples across tables (Natural Join equates identically named columns).

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q5(a))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Jun 2023 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Jun 2024 (Q1(e))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Jun 2025 (Q2(c))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Jun 2026 (Q1(d))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q081: Define super key, candidate key, and primary key (including composite primary keys) with examples :id=q081

🟠 **High Priority** • **3x (16 marks)** • *Theory*

**💡 Concept in Simple Words:**

- **Super Key:** Any set of one or more attributes that uniquely identifies every tuple in a relation (e.g., {RollNo}, {RollNo, Name}, {Email, Name}).
- **Candidate Key:** A minimal super key—removing any attribute destroys uniqueness (e.g., {RollNo} and {Email}).
- **Primary Key:** The single candidate key chosen by the database designer as the principal row identifier; must be unique and NOT NULL.
- **Composite Primary Key (Jun 2026 Q1(c)):** Yes, a composite key (combining 2+ attributes) can be a primary key whenever no single column is unique on its own—e.g., (Student_ID, Course_ID) in an Enrollment table.

**📝 Example PQP Question (Jun 2026 Q1(c)):**

Define super key and primary key. Can a composite key be a primary key? Justify. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Super Key:** Any set of one or more attributes that uniquely identifies every tuple in a relation (e.g., {RollNo}, {RollNo, Name}, {Email, Name}).
- **Candidate Key:** A minimal super key—removing any attribute destroys uniqueness (e.g., {RollNo} and {Email}).
- **Primary Key:** The single candidate key chosen by the database designer as the principal row identifier; must be unique and NOT NULL.
- **Composite Primary Key (Jun 2026 Q1(c)):** Yes, a composite key (combining 2+ attributes) can be a primary key whenever no single column is unique on its own—e.g., (Student_ID, Course_ID) in an Enrollment table.

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2025 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Jun 2026 (Q1(c))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q082: Explain entity integrity, referential integrity, and general integrity constraints with examples :id=q082

🟠 **High Priority** • **3x (15 marks)** • *Theory*

**💡 Concept in Simple Words:**

- **Domain Constraints:** Attribute values must belong to their declared atomic data type/range (e.g., age INT CHECK (age >= 18)).
- **Entity Integrity Constraint:** No attribute forming the Primary Key of a base relation may contain NULL values (otherwise tuples could not be uniquely identified).
- **Referential Integrity Constraint:** A Foreign Key value in a referencing relation must either match an existing Primary Key value in the referenced parent relation or be completely NULL (e.g., Student.p_code must exist in Programme.p_code).

**📝 Example PQP Question (Jun 2024 Q3(a)):**

Explain entity integrity and referential integrity constraints of a relation with the help of a suitable example. (6 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Domain Constraints:** Attribute values must belong to their declared atomic data type/range (e.g., age INT CHECK (age >= 18)).
- **Entity Integrity Constraint:** No attribute forming the Primary Key of a base relation may contain NULL values (otherwise tuples could not be uniquely identified).
- **Referential Integrity Constraint:** A Foreign Key value in a referencing relation must either match an existing Primary Key value in the referenced parent relation or be completely NULL (e.g., Student.p_code must exist in Programme.p_code).

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q1(e))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Jun 2024 (Q3(a))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Dec 2024 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q083: Explain self join and outer join in relational databases/SQL with examples :id=q083

⚪ **Low Priority** • **1x (6 marks)** • *Theory*

**💡 Concept in Simple Words:**

- **Self Join:** Joins a table with itself using two aliases to compare/link rows within the same relation (e.g., Employee paired with Manager via E.mgr_id = M.emp_id).Left Outer Join ($R \mathbin{\text{⟕}} S$): Preserves all rows from $R$ plus matching rows from $S$, padding unmatched $S$ columns with NULL.Right Outer Join ($R \mathbin{\text{⟖}} S$): Preserves all rows from $S$ plus matching rows from $R$, padding unmatched $R$ columns with NULL.Full Outer Join ($R \mathbin{\text{⟗}} S$): Preserves all rows from both $R$ and $S$, padding unmatched columns on either side with NULL.

**📝 Example PQP Question (Dec 2024 Q3(c)):**

Explain the self join and outer join. (6 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Self Join:** Joins a table with itself using two aliases to compare/link rows within the same relation (e.g., Employee paired with Manager via E.mgr_id = M.emp_id).Left Outer Join ($R \mathbin{\text{⟕}} S$): Preserves all rows from $R$ plus matching rows from $S$, padding unmatched $S$ columns with NULL.Right Outer Join ($R \mathbin{\text{⟖}} S$): Preserves all rows from $S$ plus matching rows from $R$, padding unmatched $R$ columns with NULL.Full Outer Join ($R \mathbin{\text{⟗}} S$): Preserves all rows from both $R$ and $S$, padding unmatched columns on either side with NULL.

</div>

> **🗓️ Asked In Papers:** [Dec 2024 (Q3(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q084: Explain Domain, Tuple, Candidate keys, Entity Integrity constraint, and Domain constraints in the context of Relations :id=q084

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Domain:** Set of permissible atomic values for an attribute (e.g., Marks ∈ [0, 100]).
- **Tuple:** A single ordered row/record representing one entity instance in a relation.
- **Candidate Keys:** Minimal sets of attributes that uniquely identify every tuple.
- **Entity Integrity:** Primary key attributes cannot take NULL values.
- **Domain Constraints:** Enforces that every attribute entry adheres to its domain's data type, format, and CHECK range.

**📝 Example PQP Question (Dec 2025 Q1(b)):**

Explain the following terms in the context of Relations :
(i) Domain
(ii) Tuple
(iii) Candidate keys
(iv) Entity Integrity constraint
(v) Domain constraints (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Domain:** Set of permissible atomic values for an attribute (e.g., Marks ∈ [0, 100]).
- **Tuple:** A single ordered row/record representing one entity instance in a relation.
- **Candidate Keys:** Minimal sets of attributes that uniquely identify every tuple.
- **Entity Integrity:** Primary key attributes cannot take NULL values.
- **Domain Constraints:** Enforces that every attribute entry adheres to its domain's data type, format, and CHECK range.

</div>

> **🗓️ Asked In Papers:** [Dec 2025 (Q1(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q085: Write a short note on the Relational Model :id=q085

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

Definition (E.
- **F. Codd, 1970):** Represents data and relationships uniformly as mathematical relations (tables) composed of columns (attributes) and unordered rows (tuples).
- **Structural Rules:** Every cell is atomic (1NF), column names are unique, rows are distinct (enforced by Primary Key), and cross-table links use Foreign Keys—manipulated declaratively via relational algebra/SQL.

**📝 Example PQP Question (Dec 2024 Q5(g)):**

Write short notes on any four of the following ; (g) Relational Model (5 marks)

<div class="q-example-answer">

**✅ Answer:**

Definition (E.
- **F. Codd, 1970):** Represents data and relationships uniformly as mathematical relations (tables) composed of columns (attributes) and unordered rows (tuples).
- **Structural Rules:** Every cell is atomic (1NF), column names are unique, rows are distinct (enforced by Primary Key), and cross-table links use Foreign Keys—manipulated declaratively via relational algebra/SQL.

</div>

> **🗓️ Asked In Papers:** [Dec 2024 (Q5(g))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q086: Compute Union and Cartesian Product on two given relations P and Q :id=q086

⚪ **Low Priority** • **1x (5 marks)** • *Numerical*

**💡 Concept in Simple Words:**

- **Note on Paper Header:** The second table is printed as Relation without Q (Dec 2023 Q1(g)).Part (i) $P \cup Q$: Contains 6 unique tuples after removing the 3 duplicates (012, xyz), (014, lmn), (017, ssd): (001, abc), (012, xyz), (014, lmn), (015, opq), (016, SSS), (017, ssd).Part (ii) $P \times Q$: Contains $5 \times 4 = 20$ tuples across 4 columns (P.Pid, P.Pname, Q.Pid, Q.Pname), pairing each of the 5 rows of $P$ with all 4 rows of $Q$ (e.g., (001, abc, 012, xyz), (001, abc, 014, lmn), (001, abc, 016, SSS), (001, abc, 017, ssd), continuing similarly for 012, 014, 015, 017 in $P$).

**📝 Example PQP Question (Dec 2023 Q1(g)):**

Consider the following relations : (2+3 marks)Relation P:PidPname001abc012xyz014lmn015opq017ssdRelation (Q):PidPname012xyz014lmn016SSS017ssdFind the following :
(i) $P \cup Q$ (Union of P & Q)
(ii) $P \times Q$ (Cartesian product of P & Q)

<div class="q-example-answer">

**✅ Answer:**

- **Note on Paper Header:** The second table is printed as Relation without Q (Dec 2023 Q1(g)).Part (i) $P \cup Q$: Contains 6 unique tuples after removing the 3 duplicates (012, xyz), (014, lmn), (017, ssd): (001, abc), (012, xyz), (014, lmn), (015, opq), (016, SSS), (017, ssd).Part (ii) $P \times Q$: Contains $5 \times 4 = 20$ tuples across 4 columns (P.Pid, P.Pname, Q.Pid, Q.Pname), pairing each of the 5 rows of $P$ with all 4 rows of $Q$ (e.g., (001, abc, 012, xyz), (001, abc, 014, lmn), (001, abc, 016, SSS), (001, abc, 017, ssd), continuing similarly for 012, 014, 015, 017 in $P$).

</div>

> **🗓️ Asked In Papers:** [Dec 2023 (Q1(g))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore')
