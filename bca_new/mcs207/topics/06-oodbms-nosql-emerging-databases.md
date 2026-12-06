# 06. OODBMS, NoSQL and Emerging Databases

> **Syllabus Units:** Block 4 Units 13, 15–16 | **Rank:** #6 | **Frequency Score:** 105.5 marks | **Coverage:** 9/10 (90%) | **Importance:** High
> **Coverage:** 13 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q050: Differentiate between Relational Database Management Systems (RDBMS) and Object-Oriented Database Management Systems (OODBMS), and explain OODBMS features :id=q050

🟠 **High Priority** • **4x (23 marks)** • *Theory / Comparison*

**💡 Concept in Simple Words:**

An **RDBMS** stores flat 2D tables connected by foreign keys, whereas an **OODBMS** stores complete programming objects (data + methods + inheritance) directly with unique Object IDs (`OID`).

**📝 Example PQP Question (Jun 2022 Q3(c)):**

Explain the features of object-oriented database management system. How is object-oriented database management system different from relational database management system ? (7 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Key Features of OODBMS:** Encapsulates data + methods into objects, assigns system-generated immutable **OIDs**, supports **class inheritance**, polymorphism, and direct object navigation without relational joins.
2. **OODBMS vs. RDBMS:**

| Feature | RDBMS | OODBMS |
| :--- | :--- | :--- |
| **Data Model** | Flat 2D tables (atomic values). | Objects (attributes + methods). |
| **Identity** | Value-based Primary Keys. | System-generated `OID`. |
| **Inheritance** | Not natively supported. | Native class hierarchy & inheritance. |
| **Query Language** | Declarative SQL. | OQL / ODL. |

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q1(d))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2022 (Q3(c))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2022 (Q1(d)(i))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2023 (Q5(a))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore')

---

### Q051: Explain complex data types in Object-Oriented and Object-Relational Database Management Systems :id=q051

🟠 **High Priority** • **4x (11.5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

Traditional SQL only allows simple atomic values per cell; **ORDBMS** adds **complex types** like arrays, nested `ROW` structures, `SET`/`MULTISET`, and `BLOB`/`CLOB` media.

**📝 Example PQP Question (Dec 2025 Q5(a)):**

Write short notes on the following: (a) Complex data types in the context of object-relational database systems (5 marks)

<div class="q-example-answer">

**✅ Answer:**

ORDBMS extends relational tables beyond 1NF atomic domains using:
1. **Structured / Row Types (`ROW`, `CREATE TYPE`):** Composite attributes stored in a column (e.g., `Address(street, city, pin)`).
2. **Collection Types (`ARRAY`, `SET`, `MULTISET`, `LIST`):** Multi-valued attributes stored directly in a cell (e.g., `phones VARCHAR(15) ARRAY[3]`).
3. **Reference Types (`REF`):** Pointers referencing tuples in typed tables via `OID`s.
4. **Large Objects (`BLOB`, `CLOB`):** Binary and character objects for images, video, and documents.

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q5(a)(i))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2023 (Q1(d)(i))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Jun 2025 (Q1(e)(i))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Dec 2025 (Q5(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q052: Explain type inheritance, object identity (OID), and reference types in OODBMS/ORDBMS :id=q052

🟡 **Medium Priority** • **2x (12 marks)** • *Long Answer / Short Answer*

**💡 Concept in Simple Words:**

A **Distributed Database** splits and/or copies data across multiple networked sites (**Fragmentation** and **Replication**) so local queries stay fast and survive single-site failures.

**📝 Example PQP Question (Dec 2023 Q4(a)):**

Justify the need for object oriented databases over relational databases. Explain complex data types, inheritance object identify and reference types with respect to object relational database systems. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Why OODBMS over RDBMS:** Eliminates **impedance mismatch** between OOP languages (C++/Java) and flat tables, handles complex nested engineering/CAD/multimedia data natively, and avoids costly multi-table joins.
2. **ORDBMS Concepts:**
   - **Complex Data Types:** `ROW`, `ARRAY`, `SET`, `MULTISET`, `BLOB`/`CLOB`.
   - **Inheritance:** `UNDER` keyword lets sub-types/sub-tables inherit attributes and methods from super-types.
   - **Object Identity (`OID`):** Unique, immutable system-generated identifier independent of attribute values.
   - **Reference Types (`REF`):** Typed pointers linking rows without value-based foreign keys.

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q5(a)(ii))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Dec 2023 (Q4(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore')

---

### Q053: Explain NoSQL databases and compare NoSQL with Relational Database Management Systems :id=q053

🟡 **Medium Priority** • **2x (8 marks)** • *Short Answer / Comparison*

**💡 Concept in Simple Words:**

**RDBMS** enforces strict tables, joins, and ACID rules; **NoSQL** drops rigid schemas (using Document, Key-Value, Column, or Graph stores) to scale horizontally across many servers.

**📝 Example PQP Question (Jun 2023 Q5(e)):**

Compare and contrast the features of the following with the help of an example : (e) No SQL database and relational database management system (4 marks)

<div class="q-example-answer">

**✅ Answer:**

| Feature | NoSQL Database | RDBMS |
| :--- | :--- | :--- |
| **Schema** | Dynamic / schema-less (Document, Key-Value, Column, Graph). | Fixed, predefined tabular schema. |
| **Consistency** | **BASE** (Basically Available, Soft state, Eventual consistency). | Strict **ACID** transactions. |
| **Scaling** | Horizontal scaling (sharding across commodity nodes). | Primarily vertical scaling. |
| **Example** | MongoDB storing flexible JSON user profiles. | PostgreSQL storing bank ledger tables. |

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q5(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2023 (Q5(e))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore')

---

### Q054: Explain multimedia databases, their applications, and challenges in designing multimedia databases :id=q054

🟡 **Medium Priority** • **2x (7.5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

**Multimedia Databases** store and index large, unstructured audio, video, and image objects (`BLOB`s) alongside metadata like duration, format, and content tags.

**📝 Example PQP Question (Jun 2025 Q5(a)):**

Write short notes on any four of the following: (a) Multimedia database and challenges in designing multimedia database (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Multimedia Database:** Stores, indexes, and retrieves large multimedia objects—images, audio, video, and animations—alongside descriptive metadata (format, duration, resolution).
- **Design Challenges:**
  1. **Huge Storage & Bandwidth:** Continuous real-time streaming requires high I/O throughput and compression (JPEG, MPEG).
  2. **Content-Based Retrieval:** Querying by visual/audio similarity (color histograms, shape, pitch) rather than exact text keywords.
  3. **Synchronization:** Maintaining lip-sync/temporal alignment between audio and video streams.

</div>

> **🗓️ Asked In Papers:** [Dec 2024 (Q1(d)(iv))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Jun 2025 (Q5(a))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q055: Explain the limitations/weaknesses of Relational Databases and the need for Object-Oriented Databases :id=q055

🟡 **Medium Priority** • **2x (7.5 marks)** • *Theory*

**💡 Concept in Simple Words:**

**GIS (Geographic Information Systems)** databases store spatial data—points, lines, and polygons (maps, roads, land parcels)—supporting location queries like nearest-neighbor and overlap.

**📝 Example PQP Question (Jun 2024 Q1(d)):**

What are the limitations of Relational Databases? Explain the need for object oriented Databases. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Limitations of Relational Databases:**
   - **1NF Atomicity:** Cannot naturally store nested structures, arrays, or multimedia without artificial splitting.
   - **Impedance Mismatch:** Mapping OOP objects in C++/Java to flat SQL rows requires complex ORM/join boilerplate.
   - **No Inheritance:** Lacks native class hierarchies and behavioral methods.
2. **Need for OODBMS:** Directly persists complex objects, inheritance, and `OID` references for CAD/CAM, GIS, and multimedia systems.

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q1(d))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Dec 2024 (Q1(d)(i))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q056: Explain Geographic Information Systems (GIS) databases :id=q056

🟡 **Medium Priority** • **2x (7 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

A **Knowledge Database (Deductive DB)** stores both facts and `IF-THEN` inference rules, allowing the system to derive new conclusions automatically.

**📝 Example PQP Question (Dec 2024 Q5(c)):**

Write short notes on any four of the following ; (c) Geographic Information Systems (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** A **Geographic Information System (GIS)** is a specialized database system for capturing, storing, querying, and visualizing **spatial (geographical)** data tied to Earth coordinates.
- **Data Types:**
  - **Vector Data:** Points (ATMs), Lines (roads/rivers), Polygons (land parcels, city boundaries).
  - **Raster Data:** Gridded satellite/aerial imagery.
- **Spatial Indexing & Applications:** Uses **R-trees** / **Quad-trees** for range and nearest-neighbor queries in urban planning, navigation, and disaster management.

</div>

> **🗓️ Asked In Papers:** [Dec 2024 (Q5(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Jun 2025 (Q1(e)(iii))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q057: Explain data fragmentation and replication in distributed databases :id=q057

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

**Graph NoSQL Databases** (like Neo4j) store data as **Nodes** and **Edges** with properties, making multi-hop relationship queries (like social networks or fraud rings) blazingly fast.

**📝 Example PQP Question (Dec 2025 Q5(d)):**

Write short notes on the following: (d) Data fragmentation and replication in the context of distributed databases (5 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Data Fragmentation:** Splitting a global relation $R$ into smaller logical fragments stored at relevant sites to improve local access:
   - **Horizontal Fragmentation:** Subsets of **rows** via selection ($\sigma_{\text{City='Delhi'}}(\text{Emp})$).
   - **Vertical Fragmentation:** Subsets of **columns** via projection ($\pi_{\text{ID, Name}}(\text{Emp})$), retaining the Primary Key.
   - **Hybrid (Mixed):** Combination of horizontal and vertical.
2. **Data Replication:** Storing multiple copies of a relation/fragment at different sites (**Full** vs. **Partial** replication) to boost **availability** and read speed, at the cost of update synchronization overhead.

</div>

> **🗓️ Asked In Papers:** [Dec 2025 (Q5(d))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q058: Explain the features of Document-based NoSQL databases with an example :id=q058

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

**Document NoSQL Databases** (like MongoDB) store self-describing **JSON/BSON documents** instead of fixed rows, allowing each record to have a flexible structure.

**📝 Example PQP Question (Dec 2025 Q1(h)):**

What are the features of 'Document-based' NoSQL database? Explain with the help of an example. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Features of Document-Based NoSQL:**
  1. Stores self-describing **JSON / BSON / XML documents** in collections instead of fixed tables.
  2. **Schema-less:** Documents in the same collection can have different fields and nested sub-documents/arrays.
  3. Supports rich secondary indexing, horizontal sharding, and high write throughput.
- **Example (MongoDB):**
```json
{ "_id": 101, "name": "Asha", "skills": ["SQL", "Python"], "address": { "city": "Delhi" } }
```

</div>

> **🗓️ Asked In Papers:** [Dec 2025 (Q1(h))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q059: Write a short note on Graph-based NoSQL databases :id=q059

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

Relational tables struggle with complex engineering/media objects because breaking nested objects into flat tables causes **impedance mismatch**—which OODBMS solves by storing objects natively.

**📝 Example PQP Question (Dec 2025 Q5(c)):**

Write short notes on the following: (c) Graph-based NoSQL databases (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** A **Graph-Based NoSQL Database** (e.g., Neo4j) models data as **Nodes** (entities), **Directed Edges** (relationships), and **Key-Value Properties** on both.
- **Key Advantages:** Traverses multi-hop relationships in $O(1)$ per hop (index-free adjacency) without expensive SQL self-joins.
- **Use Cases:** Social networks (`User -[:FOLLOWS]-> User`), fraud detection rings, and recommendation engines.

</div>

> **🗓️ Asked In Papers:** [Dec 2025 (Q5(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q060: Write a short note on Knowledge Databases :id=q060

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

An **Object-Relational DBMS (ORDBMS)** bridges the gap between SQL and OOP by keeping relational tables while adding user-defined types, inheritance, and `REF` pointers.

**📝 Example PQP Question (Jun 2025 Q5(b)):**

Write short notes on any four of the following: (b) Knowledge databases (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** A **Knowledge Database (Deductive Database)** combines a traditional database of **facts** (extensional DB) with logical **inference rules** (intensional DB, e.g., Datalog/Prolog) to derive new knowledge automatically.
- **Example:** Given facts `Parent(A, B)` and `Parent(B, C)`, the rule `Grandparent(X, Z) :- Parent(X, Y), Parent(Y, Z)` infers `Grandparent(A, C)` without storing it explicitly.

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q5(b))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q061: Write a short note on Object-Relational Database Systems (ORDBMS) :id=q061

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

In an OODBMS, **Type Inheritance** lets a subtype (like `Manager`) reuse attributes and methods from a supertype (`Employee`), while **OIDs** give every object a permanent, value-independent identity.

**📝 Example PQP Question (Dec 2024 Q5(a)):**

Write short notes on any four of the following ; (a) Object-relational database system (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** An **Object-Relational DBMS (ORDBMS)** extends an RDBMS with object-oriented capabilities while preserving SQL and tabular storage.
- **Key Features:** User-defined types (`CREATE TYPE`), collection types (`ARRAY`, `MULTISET`), type/table inheritance (`UNDER`), `OID`/`REF` pointers, and stored methods—ideal when an app needs both SQL reporting and complex data types.

</div>

> **🗓️ Asked In Papers:** [Dec 2024 (Q5(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q062: Explain Object Definition Language (ODL) in the context of OODBMS/ORDBMS :id=q062

⚪ **Low Priority** • **1x (4 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

**ODL (Object Definition Language)** is the OODBMS equivalent of SQL's `CREATE TABLE`—it defines object classes, attributes, relationships, and operations.

**📝 Example PQP Question (Dec 2022 Q5(a)(iii)):**

Explain the following in the context of object oriented and object relational database management systems : (iii) Object definition language (4 marks)

<div class="q-example-answer">

**✅ Answer:**

- **ODL (Object Definition Language):** The standardized specification language (by ODMG) used in OODBMSs to define object classes, attributes, relationships, and method signatures—analogous to SQL's `CREATE TABLE` DDL.
- **Example:**
```text
class Student {
    attribute string roll_no;
    attribute string name;
    relationship Set<Course> enrolls_in inverse Course::enrolled_by;
};
```

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q5(a)(iii))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore')
