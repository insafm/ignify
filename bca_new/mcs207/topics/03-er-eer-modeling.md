# 03. ER and EER Modeling

> **Syllabus Units:** Block 1 Unit 3 | **Rank:** #3 | **Frequency Score:** 134.0 marks | **Coverage:** 10/10 (100%) | **Importance:** Very High
> **Coverage:** 7 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q024: Design an ER diagram and convert it to normalized relational tables for a given business scenario (entities, attributes, relationships, constraints, and keys) :id=q024

🔴 **Very High Priority** • **8x (92 marks)** • *Diagram / Case Study*

**💡 Concept in Simple Words:**

The 6-step ER method turns a plain-English business description into a clean database design: spot the nouns (entities) and their properties (attributes), connect them with relationships and cardinalities, draw the ER diagram, and convert many-to-many links into junction tables.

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

**(i) Entities (2 marks):** `Item`, `Customer` (with M:N relationship `Purchase`).

**(ii) Attributes (2 marks):**
- `Item`: `item_id`, `item_name`, `price_per_unit`, `stock_units`
- `Customer`: `customer_no`, `phone`, `address`
- `Purchase` (relationship attribute): `quantity`

**(iii) Relationships (2 marks):**
- `Customer` **purchases** `Item` with **M:N (Many-to-Many)** cardinality (a customer can buy many items; an item can be bought by many customers).

**(iv) Primary Key & Foreign Key Constraints (2 marks):**
- `Item`: PK = `item_id`
- `Customer`: PK = `customer_no`
- `Purchase`: Composite PK = `(customer_no, item_id)`, FK `customer_no` references `Customer(customer_no)`, FK `item_id` references `Item(item_id)`

**(v) E-R Diagram (2 marks):**
```text
[Customer] ---(M)--- <Purchases> ---(N)--- [Item]
 (customer_no*,        (quantity)          (item_id*, item_name,
  phone, address)                           price_per_unit, stock_units)
```

**(vi) Relational Schema Conversion (2 marks):**
- `Item(item_id, item_name, price_per_unit, stock_units)`
- `Customer(customer_no, phone, address)`
- `Purchase(customer_no, item_id, quantity)`

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q1(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2022 (Q1(a))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2022 (Q1(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2023 (Q1(a))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Dec 2023 (Q1(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Jun 2024 (Q1(f))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Dec 2024 (Q1(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Jun 2025 (Q1(a))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q025: Explain weak entity and strong entity in ER modeling with an example :id=q025

🟠 **High Priority** • **3x (13 marks)** • *Short Answer / Comparison*

**💡 Concept in Simple Words:**

A **Strong Entity** stands on its own with its own Primary Key (like `Employee`), whereas a **Weak Entity** cannot exist without an owner (like `Dependent`) and borrows the owner's key.

**📝 Example PQP Question (Dec 2023 Q5(i)):**

Write short notes on the following: (i) Weak entity and strong entity (5 marks)

<div class="q-example-answer">

**✅ Answer:**

| Feature | Strong Entity | Weak Entity |
| :--- | :--- | :--- |
| **Existence** | Independent of other entities. | Depends on an **identifying (owner)** strong entity. |
| **Primary Key** | Has its own full Primary Key. | Lacks a full PK; has a **partial key (discriminator)**. |
| **Participation** | Optional or total. | Always **total participation** in identifying relationship. |
| **ER Notation** | Single rectangle, solid underline. | **Double rectangle**, **double diamond**, dashed underline. |
| **Example** | `Employee(Emp_ID, Name)` | `Dependent(Dep_Name, Age)` owned by `Employee` |

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q5(e))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2022 (Q5(b))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2023 (Q5(i))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore')

---

### Q026: Discuss the Entity-Relationship (E-R) model, its key components (entities, attributes, relationships), and how it aids database design :id=q026

🟡 **Medium Priority** • **1x (10 marks)** • *Long Answer / Theory*

**💡 Concept in Simple Words:**

Enhanced ER (EER) adds object-oriented inheritance (`IS-A`) to ER diagrams: **Generalization** merges similar entities into a parent (bottom-up), while **Specialization** splits a parent into specialized subtypes (top-down).

**📝 Example PQP Question (Dec 2025 Q3(b)):**

Discuss the Entity-Relationship (E-R) Model, focusing on its key components : entities, attributes and relationships. How does it aid in database design? (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Key Components of the E-R Model:**
   - **Entities:** Real-world distinguishable objects (Strong vs. Weak entities, represented by rectangles).
   - **Attributes:** Properties describing entities—Simple/Composite, Single-valued/Multivalued (double oval), Stored/Derived (dashed oval), Key (underlined).
   - **Relationships:** Associations among entities (diamonds) with **Degree** (unary, binary, ternary), **Cardinality** (`1:1`, `1:N`, `M:N`), and **Participation** (total/partial).
2. **How It Aids Database Design:** Provides a visual, DBMS-independent conceptual blueprint that clarifies business rules early, eliminates ambiguity before writing SQL DDL, and maps systematically into normalized relational tables.

</div>

> **🗓️ Asked In Papers:** [Dec 2025 (Q3(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q027: Illustrate the conversion of an ER diagram to a Relational database, and differentiate DBMS from RDBMS :id=q027

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer / Comparison*

**💡 Concept in Simple Words:**

A **DBMS** is general software for storing and querying data (including files/hierarchical/NoSQL), whereas an **RDBMS** specifically organizes data into linked 2D tables enforcing keys and relational rules.

**📝 Example PQP Question (Jun 2026 Q1(e)):**

Illustrate the conversion of ER diagram to Relational database. How does DBMS differ from RDBMS? (5 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **ER-to-Relational Conversion Rules:**
   - **Strong Entity** $\to$ Table with all simple attributes and its Primary Key.
   - **Weak Entity** $\to$ Table including owner's PK as FK + partial key as composite PK.
   - **1:N Relationship** $\to$ Add the `1`-side's PK as an FK on the `N`-side table.
   - **M:N Relationship** $\to$ Create a new junction table with both PKs as FKs + relationship attributes.
   - **Multivalued Attribute** $\to$ Create a separate table `(Entity_PK, Attribute)`.
2. **DBMS vs. RDBMS:**
   - **DBMS** stores data in files, trees, or graphs without mandatory relational constraints (e.g., XML/file DBMS).
   - **RDBMS** stores data strictly in 2D tables enforcing `PRIMARY KEY`, `FOREIGN KEY`, and Codd's relational rules (e.g., MySQL, PostgreSQL).

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q1(e))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q028: Write a short note on the Enhanced E-R (EER) model :id=q028

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

An ER diagram is the visual blueprint of a database showing entities (rectangles), attributes (ovals), and relationships (diamonds), which maps directly into SQL tables.

**📝 Example PQP Question (Jun 2025 Q5(g)):**

Write short notes on any four of the following: (g) Enhanced E-R model (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** The **Enhanced Entity-Relationship (EER)** model extends basic ER modeling with semantic concepts for complex applications:
  1. **Superclass / Subclass (`IS-A`):** Hierarchical inheritance where subclasses inherit all attributes and relationships of the superclass (e.g., `Employee → {Manager, Engineer}`).
  2. **Specialization (Top-Down):** Defining specialized subgroups of an entity based on distinguishing characteristics.
  3. **Generalization (Bottom-Up):** Abstracting common features of multiple entities (e.g., `Car`, `Truck`) into a shared superclass (`Vehicle`).
  4. **Constraints:** Disjoint (`d`) vs. Overlapping (`o`), and Total (double line) vs. Partial participation.

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q5(g))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q029: Explain generalization and specialization in the context of the E-R model with an example :id=q029

⚪ **Low Priority** • **1x (5 marks)** • *Theory*

**💡 Concept in Simple Words:**

A **Multivalued Attribute** (like a person having multiple phone numbers, drawn as a double oval) cannot fit in a single relational cell, so it is converted into its own separate table linked by a foreign key.

**📝 Example PQP Question (Dec 2022 Q2(c)):**

Explain the concept of generalization and specialization in the context of E-R model, with the help of an example. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Generalization (Bottom-Up):** Combines multiple entity sets sharing common attributes into a higher-level superclass.
  - *Example:* Merging `Car(reg_no, seats)` and `Truck(reg_no, tonnage)` into a common superclass `Vehicle(reg_no, model)`.
- **Specialization (Top-Down):** Divides a superclass into distinct subclasses with specialized attributes.
  - *Example:* Specializing `Employee(emp_id, name)` into `Salaried_Emp(salary)` and `Hourly_Emp(hourly_rate)`.

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q2(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore')

---

### Q030: Explain one-to-one (1:1) and many-to-many (M:N) relationships in an ER diagram :id=q030

⚪ **Low Priority** • **1x (4 marks)** • *Short Answer / Diagram*

**💡 Concept in Simple Words:**

ER modeling separates *things* (entities) from *connections* (relationships), and cardinality (`1:1`, `1:N`, `M:N`) tells you how many records on one side can link to the other.

**📝 Example PQP Question (Dec 2021 Q2(d)):**

Explain the one-to-one and many-to-many relationship in ER-diagram. (4 marks)

<div class="q-example-answer">

**✅ Answer:**

- **One-to-One (`1:1`) Relationship:** Each entity instance in set $A$ associates with at most one instance in set $B$, and vice versa.
  - *Example:* `Employee` `1 --- 1` `Parking_Slot` (each employee gets at most one slot).
- **Many-to-Many (`M:N`) Relationship:** An entity instance in $A$ can associate with many instances in $B$, and an instance in $B$ can associate with many in $A$.
  - *Example:* `Student` `M --- N` `Course` (a student enrolls in many courses; a course has many students).

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q2(d))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore')
