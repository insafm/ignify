# 03. ER and EER Modeling

> **Syllabus Units:** Block 1 Unit 3 | **Rank:** #3 | **Frequency Score:** 134.0 marks | **Coverage:** 10/10 (100%) | **Importance:** Very High
> **Coverage:** 7 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q024: Design an ER diagram and convert it to normalized relational tables for a given business scenario (entities, attributes, relationships, constraints, and keys) :id=q024

🔴 **Very High Priority** • **8x (92 marks)** • *Diagram / Case Study*

**💡 Concept in Simple Words:**

- **Identify Entities:** Extract nouns with independent existence (e.g., for Jun 2025 Q1(a): Item, Customer).
- **List Attributes:** Underline primary keys (item_id, cust_no); mark composite (address) or multivalued (phone) attributes explicitly.
- **Identify Relationships & Cardinality:** Use action verbs with ratios (1:1, 1:N, M:N) and attach descriptive attributes to M:N relationships (e.g., quantity on Purchases).
- **List Constraints:** Specify primary keys, foreign keys (ON DELETE/NOT NULL), and domain constraints (price > 0, stock >= 0).
- **Draw ER Diagram:** Draw rectangles (entities), ovals (attributes), diamonds (relationships), and cardinality labels (M, N, 1).
- **Convert ER to Relations:** Map each strong entity to a table, embed 1-side PK as FK in N-side for 1:N, and convert each M:N relationship into a junction table with composite PK (PK1, PK2) plus relationship attributes (e.g., Purchase(cust_no, item_id, quantity)).

**📝 Example PQP Question (Jun 2025 Q1(a)):**

A departmental store keeps the following information about its items and customers :
• The unique item identifier of each item
• The name of each item
• The price per unit of each item
• The number of units of each item in stock
• A unique customer number for each customer
• The phone number and address of each customer
• The list of items purchased by each customer along with quantity
Perform the following tasks for the description given above :
(i) List all the entities. (2 marks)
(ii) List the attributes of the entities. (2 marks)
(iii) Identify relationships between/among entities. (2 marks)
(iv) List the primary key and foreign key constraints. (2 marks)
(v) Draw the E-R diagram. (2 marks)
(vi) Convert E-R diagram to relations. (2 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Identify Entities:** Extract nouns with independent existence (e.g., for Jun 2025 Q1(a): Item, Customer).
- **List Attributes:** Underline primary keys (item_id, cust_no); mark composite (address) or multivalued (phone) attributes explicitly.
- **Identify Relationships & Cardinality:** Use action verbs with ratios (1:1, 1:N, M:N) and attach descriptive attributes to M:N relationships (e.g., quantity on Purchases).
- **List Constraints:** Specify primary keys, foreign keys (ON DELETE/NOT NULL), and domain constraints (price > 0, stock >= 0).
- **Draw ER Diagram:** Draw rectangles (entities), ovals (attributes), diamonds (relationships), and cardinality labels (M, N, 1).
- **Convert ER to Relations:** Map each strong entity to a table, embed 1-side PK as FK in N-side for 1:N, and convert each M:N relationship into a junction table with composite PK (PK1, PK2) plus relationship attributes (e.g., Purchase(cust_no, item_id, quantity)).

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q1(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2022 (Q1(a))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2022 (Q1(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2023 (Q1(a))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Dec 2023 (Q1(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Jun 2024 (Q1(f))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Dec 2024 (Q1(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Jun 2025 (Q1(a))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q025: Explain weak entity and strong entity in ER modeling with an example :id=q025

🟠 **High Priority** • **3x (13 marks)** • *Short Answer / Comparison*

**💡 Concept in Simple Words:**

- **Strong Entity:** Exists independently, possesses its own complete primary key, represented by a single rectangle. Example: Employee(EmpID, Name).
- **Weak Entity:** Depends on an identifying (owner) strong entity for existence (total participation), lacks a standalone primary key (has only a partial key / discriminator underlined with dashes), and is represented by a double rectangle connected via a double diamond.
- **Example:** Dependent(Dep_Name, Age, Relation) owned by Employee via Has_Dependent; Dependent's relational PK is (EmpID, Dep_Name).

**📝 Example PQP Question (Dec 2023 Q5(i)):**

Write short notes on the following: (i) Weak entity and strong entity (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Strong Entity:** Exists independently, possesses its own complete primary key, represented by a single rectangle. Example: Employee(EmpID, Name).
- **Weak Entity:** Depends on an identifying (owner) strong entity for existence (total participation), lacks a standalone primary key (has only a partial key / discriminator underlined with dashes), and is represented by a double rectangle connected via a double diamond.
- **Example:** Dependent(Dep_Name, Age, Relation) owned by Employee via Has_Dependent; Dependent's relational PK is (EmpID, Dep_Name).

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q5(e))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2022 (Q5(b))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2023 (Q5(i))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore')

---

### Q026: Discuss the Entity-Relationship (E-R) model, its key components (entities, attributes, relationships), and how it aids database design :id=q026

🟡 **Medium Priority** • **1x (10 marks)** • *Long Answer / Theory*

**💡 Concept in Simple Words:**

- **Core Purpose:** High-level conceptual data model translating ambiguous business requirements into a visual blueprint before writing SQL tables.
- **Entities & Entity Sets:** Distinguishable real-world objects (strong vs. weak).
- **Attributes:** Properties describing entities—simple vs. composite (Name), single-valued vs. multivalued (Phone), stored vs. derived (Age from DOB), and key attributes.
- **Relationships & Constraints:** Associations among entities with degree (binary, ternary), cardinality ratios (1:1, 1:N, M:N), and participation (total vs. partial).
- **Design Value:** Eliminates redundancy early, clarifies business rules with stakeholders, and maps deterministically to normalized relational schemas.

**📝 Example PQP Question (Dec 2025 Q3(b)):**

Discuss the Entity-Relationship (E-R) Model, focusing on its key components : entities, attributes and relationships. How does it aid in database design? (10 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Core Purpose:** High-level conceptual data model translating ambiguous business requirements into a visual blueprint before writing SQL tables.
- **Entities & Entity Sets:** Distinguishable real-world objects (strong vs. weak).
- **Attributes:** Properties describing entities—simple vs. composite (Name), single-valued vs. multivalued (Phone), stored vs. derived (Age from DOB), and key attributes.
- **Relationships & Constraints:** Associations among entities with degree (binary, ternary), cardinality ratios (1:1, 1:N, M:N), and participation (total vs. partial).
- **Design Value:** Eliminates redundancy early, clarifies business rules with stakeholders, and maps deterministically to normalized relational schemas.

</div>

> **🗓️ Asked In Papers:** [Dec 2025 (Q3(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q027: Illustrate the conversion of an ER diagram to a Relational database, and differentiate DBMS from RDBMS :id=q027

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer / Comparison*

**💡 Concept in Simple Words:**

- **ER-to-Relational Mapping Rules:** (1) Strong entity → table with PK; (2) Weak entity → table with owner PK + discriminator as composite PK; (3) 1:N relationship → add 1-side PK as FK on N-side; (4) M:N relationship → new junction table with both PKs as composite PK; (5) Multivalued attribute → separate table (Owner_PK, Attr).FeatureDBMSRDBMSData StorageFiles, hierarchical trees, or network graphsStructured 2D tables (relations with rows & columns)Relationships & IntegrityMinimal or manual linkage; no formal normalizationEnforces PK/FK referential integrity and Codd's rulesConcurrency & Multi-UserTypically single-user or limited lockingFull ACID transactions, SQL, multi-user concurrencyExamplesXML DBs, basic file systemsOracle, MySQL, PostgreSQL

**📝 Example PQP Question (Jun 2026 Q1(e)):**

Illustrate the conversion of ER diagram to Relational database. How does DBMS differ from RDBMS? (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **ER-to-Relational Mapping Rules:** (1) Strong entity → table with PK; (2) Weak entity → table with owner PK + discriminator as composite PK; (3) 1:N relationship → add 1-side PK as FK on N-side; (4) M:N relationship → new junction table with both PKs as composite PK; (5) Multivalued attribute → separate table (Owner_PK, Attr).FeatureDBMSRDBMSData StorageFiles, hierarchical trees, or network graphsStructured 2D tables (relations with rows & columns)Relationships & IntegrityMinimal or manual linkage; no formal normalizationEnforces PK/FK referential integrity and Codd's rulesConcurrency & Multi-UserTypically single-user or limited lockingFull ACID transactions, SQL, multi-user concurrencyExamplesXML DBs, basic file systemsOracle, MySQL, PostgreSQL

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q1(e))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q028: Write a short note on the Enhanced E-R (EER) model :id=q028

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Definition:** Extends the basic ER model with semantic object-oriented modeling constructs for complex enterprise domains.
- **Key EER Constructs:** Superclass/Subclass (IS-A) relationships with attribute inheritance, Specialization (top-down division, e.g., Employee → Engineer, Technician), Generalization (bottom-up abstraction, e.g., Car, Truck → Vehicle), Constraints (Disjoint [d] vs. Overlapping [o]; Total vs. Partial), and Aggregation (treating a relationship as a higher-level entity).

**📝 Example PQP Question (Jun 2025 Q5(g)):**

Write short notes on any four of the following: (g) Enhanced E-R model (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** Extends the basic ER model with semantic object-oriented modeling constructs for complex enterprise domains.
- **Key EER Constructs:** Superclass/Subclass (IS-A) relationships with attribute inheritance, Specialization (top-down division, e.g., Employee → Engineer, Technician), Generalization (bottom-up abstraction, e.g., Car, Truck → Vehicle), Constraints (Disjoint [d] vs. Overlapping [o]; Total vs. Partial), and Aggregation (treating a relationship as a higher-level entity).

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q5(g))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q029: Explain generalization and specialization in the context of the E-R model with an example :id=q029

⚪ **Low Priority** • **1x (5 marks)** • *Theory*

**💡 Concept in Simple Words:**

- **Specialization (Top-Down):** Defining specialized subclasses from a single superclass based on distinguishing attributes or roles (e.g., Account(AccNo, Balance) specialized into Savings_Account(InterestRate) and Current_Account(OverdraftLimit)).
- **Generalization (Bottom-Up):** Abstracting common attributes from multiple distinct entity sets into a generalized superclass (e.g., Student and Faculty generalized into Person(ID, Name, Address)).
- **Key Mechanism:** Subclasses inherit all attributes and relationships of the superclass via IS-A triangles.

**📝 Example PQP Question (Dec 2022 Q2(c)):**

Explain the concept of generalization and specialization in the context of E-R model, with the help of an example. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Specialization (Top-Down):** Defining specialized subclasses from a single superclass based on distinguishing attributes or roles (e.g., Account(AccNo, Balance) specialized into Savings_Account(InterestRate) and Current_Account(OverdraftLimit)).
- **Generalization (Bottom-Up):** Abstracting common attributes from multiple distinct entity sets into a generalized superclass (e.g., Student and Faculty generalized into Person(ID, Name, Address)).
- **Key Mechanism:** Subclasses inherit all attributes and relationships of the superclass via IS-A triangles.

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q2(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore')

---

### Q030: Explain one-to-one (1:1) and many-to-many (M:N) relationships in an ER diagram :id=q030

⚪ **Low Priority** • **1x (4 marks)** • *Short Answer / Diagram*

**💡 Concept in Simple Words:**

- **One-to-One (1:**1): Each instance of entity $A$ associates with at most one instance of entity $B$, and vice versa (e.g., Department 1 — Manages — 1 Manager, or Person 1 — Has — 1 Passport). Mapped by placing PK of one side as a UNIQUE FK in the other.
- **Many-to-Many (M:**N): An instance of $A$ can associate with multiple instances of $B$, and an instance of $B$ with multiple instances of $A$ (e.g., Student M — Enrolls_In — N Course). Always mapped into a separate associative table containing both primary keys.

**📝 Example PQP Question (Dec 2021 Q2(d)):**

Explain the one-to-one and many-to-many relationship in ER-diagram. (4 marks)

<div class="q-example-answer">

**✅ Answer:**

- **One-to-One (1:**1): Each instance of entity $A$ associates with at most one instance of entity $B$, and vice versa (e.g., Department 1 — Manages — 1 Manager, or Person 1 — Has — 1 Passport). Mapped by placing PK of one side as a UNIQUE FK in the other.
- **Many-to-Many (M:**N): An instance of $A$ can associate with multiple instances of $B$, and an instance of $B$ with multiple instances of $A$ (e.g., Student M — Enrolls_In — N Course). Always mapped into a separate associative table containing both primary keys.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q2(d))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore')
