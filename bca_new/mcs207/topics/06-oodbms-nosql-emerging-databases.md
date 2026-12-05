# 06. OODBMS, NoSQL and Emerging Databases

> **Syllabus Units:** Block 4 Units 13, 15–16 | **Rank:** #6 | **Frequency Score:** 105.5 marks | **Coverage:** 9/10 (90%) | **Importance:** High
> **Coverage:** 13 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q050: Differentiate between Relational Database Management Systems (RDBMS) and Object-Oriented Database Management Systems (OODBMS), and explain OODBMS features :id=q050

🟠 **High Priority** • **4x (23 marks)** • *Theory / Comparison*

**💡 Concept in Simple Words:**

- **Core OODBMS Features:** Supports Object Identity (OID) (immutable system-generated ID), encapsulation (data + methods bundled in classes), inheritance (subclass hierarchies), polymorphism, and complex/nested objects (eliminating object-relational impedance mismatch).FeatureRDBMSOODBMSBasic UnitTuple/row inside flat 2D tablesPersistent Object (state + behavior/methods)IdentityValue-based Primary KeysSystem-generated immutable OIDData TypesSimple atomic/scalar typesComplex nested types, multimedia, arrays, referencesRelationshipsForeign keys & runtime JOINsDirect object references/pointers (REF) & inheritanceQuery StandardStandardized SQLOQL / ODL (ODMG standard), tightly coupled to OOP

**📝 Example PQP Question (Jun 2022 Q3(c)):**

Explain the features of object-oriented database management system. How is object-oriented database management system different from relational database management system ? (7 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Core OODBMS Features:** Supports Object Identity (OID) (immutable system-generated ID), encapsulation (data + methods bundled in classes), inheritance (subclass hierarchies), polymorphism, and complex/nested objects (eliminating object-relational impedance mismatch).FeatureRDBMSOODBMSBasic UnitTuple/row inside flat 2D tablesPersistent Object (state + behavior/methods)IdentityValue-based Primary KeysSystem-generated immutable OIDData TypesSimple atomic/scalar typesComplex nested types, multimedia, arrays, referencesRelationshipsForeign keys & runtime JOINsDirect object references/pointers (REF) & inheritanceQuery StandardStandardized SQLOQL / ODL (ODMG standard), tightly coupled to OOP

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q1(d))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2022 (Q3(c))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2022 (Q1(d)(i))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2023 (Q5(a))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore')

---

### Q051: Explain complex data types in Object-Oriented and Object-Relational Database Management Systems :id=q051

🟠 **High Priority** • **4x (11.5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Purpose:** Overcomes RDBMS 1NF atomicity restrictions by allowing attributes to hold structured, nested, or collection values natively.
- **Structured / Row Types (ROW):** Nested composite attributes (e.g., Address ROW(street VARCHAR(30), city VARCHAR(20))).
- **Collection Types:** ARRAY (ordered fixed/bounded lists) and MULTISET (unordered bags allowing duplicates).
- **User-Defined Types (UDTs):** Custom object types with methods (e.g., CREATE TYPE Point AS (x FLOAT, y FLOAT)).
- **Large Objects (BLOB, CLOB):** Binary/character streams for images, audio, video, and XML/JSON documents.

**📝 Example PQP Question (Dec 2025 Q5(a)):**

Write short notes on the following: (a) Complex data types in the context of object-relational database systems (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Purpose:** Overcomes RDBMS 1NF atomicity restrictions by allowing attributes to hold structured, nested, or collection values natively.
- **Structured / Row Types (ROW):** Nested composite attributes (e.g., Address ROW(street VARCHAR(30), city VARCHAR(20))).
- **Collection Types:** ARRAY (ordered fixed/bounded lists) and MULTISET (unordered bags allowing duplicates).
- **User-Defined Types (UDTs):** Custom object types with methods (e.g., CREATE TYPE Point AS (x FLOAT, y FLOAT)).
- **Large Objects (BLOB, CLOB):** Binary/character streams for images, audio, video, and XML/JSON documents.

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q5(a)(i))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2023 (Q1(d)(i))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Jun 2025 (Q1(e)(i))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Dec 2025 (Q5(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q052: Explain type inheritance, object identity (OID), and reference types in OODBMS/ORDBMS :id=q052

🟡 **Medium Priority** • **2x (12 marks)** • *Long Answer / Short Answer*

**💡 Concept in Simple Words:**

- **Need over RDBMS:** Traditional RDBMS struggles with CAD/CAM, spatial, and multimedia objects requiring nested structures and OOP alignment.
- **Type Inheritance:** Allows a subtype (CREATE TYPE Student UNDER Person) or subtable (CREATE TABLE Students OF Student UNDER People) to inherit all attributes and methods of its supertype while adding specialized fields.
- **Object Identity (OID):** Unique, immutable, system-assigned identifier independent of attribute values—survives state updates unlike user-defined primary keys.
- **Reference Types (REF):** Pointers storing the OID of another object (dept REF(Department)), enabling direct path navigation (emp.dept->dname) without explicit relational joins.

**📝 Example PQP Question (Dec 2023 Q4(a)):**

Justify the need for object oriented databases over relational databases. Explain complex data types, inheritance object identify and reference types with respect to object relational database systems. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Need over RDBMS:** Traditional RDBMS struggles with CAD/CAM, spatial, and multimedia objects requiring nested structures and OOP alignment.
- **Type Inheritance:** Allows a subtype (CREATE TYPE Student UNDER Person) or subtable (CREATE TABLE Students OF Student UNDER People) to inherit all attributes and methods of its supertype while adding specialized fields.
- **Object Identity (OID):** Unique, immutable, system-assigned identifier independent of attribute values—survives state updates unlike user-defined primary keys.
- **Reference Types (REF):** Pointers storing the OID of another object (dept REF(Department)), enabling direct path navigation (emp.dept->dname) without explicit relational joins.

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q5(a)(ii))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Dec 2023 (Q4(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore')

---

### Q053: Explain NoSQL databases and compare NoSQL with Relational Database Management Systems :id=q053

🟡 **Medium Priority** • **2x (8 marks)** • *Short Answer / Comparison*

**💡 Concept in Simple Words:**

- **NoSQL Concept:** Non-relational ("Not Only SQL"), schema-flexible distributed databases designed for horizontal scaling, high write throughput, and unstructured/semi-structured big data across four models: Key-Value, Document, Column-Family, and Graph.FeatureRDBMSNoSQLSchemaStrict predefined tabular schema (Schema-on-Write)Dynamic / schema-less (Schema-on-Read)ScalingVertical scaling (scale-up CPU/RAM)Horizontal scaling (sharding across commodity nodes)ConsistencyStrong ACID transactionsBASE (Basically Available, Soft-state, Eventual consistency)ExamplesMySQL, PostgreSQL, OracleMongoDB, Cassandra, Redis, Neo4j

**📝 Example PQP Question (Jun 2023 Q5(e)):**

Compare and contrast the features of the following with the help of an example : (e) No SQL database and relational database management system (4 marks)

<div class="q-example-answer">

**✅ Answer:**

- **NoSQL Concept:** Non-relational ("Not Only SQL"), schema-flexible distributed databases designed for horizontal scaling, high write throughput, and unstructured/semi-structured big data across four models: Key-Value, Document, Column-Family, and Graph.FeatureRDBMSNoSQLSchemaStrict predefined tabular schema (Schema-on-Write)Dynamic / schema-less (Schema-on-Read)ScalingVertical scaling (scale-up CPU/RAM)Horizontal scaling (sharding across commodity nodes)ConsistencyStrong ACID transactionsBASE (Basically Available, Soft-state, Eventual consistency)ExamplesMySQL, PostgreSQL, OracleMongoDB, Cassandra, Redis, Neo4j

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q5(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2023 (Q5(e))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore')

---

### Q054: Explain multimedia databases, their applications, and challenges in designing multimedia databases :id=q054

🟡 **Medium Priority** • **2x (7.5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Definition:** Databases managing diverse continuous and static media types—text, high-res images, audio, video, and animations—alongside synchronization metadata.
- **Applications:** Digital libraries, streaming/VOD platforms, medical imaging (MRI/CT archives), e-learning portals, and surveillance systems.
- **Design Challenges:** (1) Massive storage/compression needs (BLOBs, MPEG/JPEG), (2) Real-time QoS and synchronization (lip-syncing audio/video streams without jitter), (3) Content-Based Retrieval (searching by color, shape, or audio signature rather than exact text keys), and (4) Heterogeneous indexing/versioning.

**📝 Example PQP Question (Jun 2025 Q5(a)):**

Write short notes on any four of the following: (a) Multimedia database and challenges in designing multimedia database (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** Databases managing diverse continuous and static media types—text, high-res images, audio, video, and animations—alongside synchronization metadata.
- **Applications:** Digital libraries, streaming/VOD platforms, medical imaging (MRI/CT archives), e-learning portals, and surveillance systems.
- **Design Challenges:** (1) Massive storage/compression needs (BLOBs, MPEG/JPEG), (2) Real-time QoS and synchronization (lip-syncing audio/video streams without jitter), (3) Content-Based Retrieval (searching by color, shape, or audio signature rather than exact text keys), and (4) Heterogeneous indexing/versioning.

</div>

> **🗓️ Asked In Papers:** [Dec 2024 (Q1(d)(iv))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Jun 2025 (Q5(a))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q055: Explain the limitations/weaknesses of Relational Databases and the need for Object-Oriented Databases :id=q055

🟡 **Medium Priority** • **2x (7.5 marks)** • *Theory*

**💡 Concept in Simple Words:**

1NF Flat Table Restriction: Forces complex hierarchical/nested objects to be decomposed across many tables, requiring expensive runtime joins.
- **Impedance Mismatch:** Poor mapping between imperative OOP languages (Java/C++ objects, pointers, inheritance) and declarative set-based SQL.
- **Weak Support for Complex Data & Behavior:** Cannot natively encapsulate methods with data or efficiently manage CAD, spatial, and multimedia streams.
- **Need for OODBMS:** Preserves complex object graphs, inheritance, and OIDs directly on disk for engineering, GIS, and multimedia applications.

**📝 Example PQP Question (Jun 2024 Q1(d)):**

What are the limitations of Relational Databases? Explain the need for object oriented Databases. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

1NF Flat Table Restriction: Forces complex hierarchical/nested objects to be decomposed across many tables, requiring expensive runtime joins.
- **Impedance Mismatch:** Poor mapping between imperative OOP languages (Java/C++ objects, pointers, inheritance) and declarative set-based SQL.
- **Weak Support for Complex Data & Behavior:** Cannot natively encapsulate methods with data or efficiently manage CAD, spatial, and multimedia streams.
- **Need for OODBMS:** Preserves complex object graphs, inheritance, and OIDs directly on disk for engineering, GIS, and multimedia applications.

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q1(d))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Dec 2024 (Q1(d)(i))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q056: Explain Geographic Information Systems (GIS) databases :id=q056

🟡 **Medium Priority** • **2x (7 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Definition:** Specialized spatial databases designed to capture, store, query, analyze, and visualize geographically referenced (geospatial) data tied to Earth coordinates.
- **Data Representation:** Vector model (points, lines/polylines, polygons for roads, rivers, parcels) and Raster model (pixel grids for satellite imagery, elevation maps), linked to non-spatial attribute tables.
- **Spatial Indexing & Uses:** Uses R-trees/Quad-trees for proximity/overlap queries (nearest hospital, flood-zone overlap); applied in urban planning, navigation, disaster management, and agriculture.

**📝 Example PQP Question (Dec 2024 Q5(c)):**

Write short notes on any four of the following ; (c) Geographic Information Systems (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** Specialized spatial databases designed to capture, store, query, analyze, and visualize geographically referenced (geospatial) data tied to Earth coordinates.
- **Data Representation:** Vector model (points, lines/polylines, polygons for roads, rivers, parcels) and Raster model (pixel grids for satellite imagery, elevation maps), linked to non-spatial attribute tables.
- **Spatial Indexing & Uses:** Uses R-trees/Quad-trees for proximity/overlap queries (nearest hospital, flood-zone overlap); applied in urban planning, navigation, disaster management, and agriculture.

</div>

> **🗓️ Asked In Papers:** [Dec 2024 (Q5(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Jun 2025 (Q1(e)(iii))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q057: Explain data fragmentation and replication in distributed databases :id=q057

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Horizontal Fragmentation:** Splits a global relation into subsets of rows via selection ($\sigma_p(R)$, e.g., Branch = 'Delhi').
- **Vertical Fragmentation:** Splits a global relation into subsets of columns via projection ($\pi_{cols}(R)$, always retaining the primary key for lossless reconstruction).
- **Hybrid/Mixed Fragmentation:** Combines horizontal and vertical splits across distributed sites.
- **Data Replication:** Stores identical copies of a relation/fragment at multiple network nodes (Full vs. Partial replication), improving read availability and fault tolerance at the expense of higher update synchronization overhead.

**📝 Example PQP Question (Dec 2025 Q5(d)):**

Write short notes on the following: (d) Data fragmentation and replication in the context of distributed databases (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Horizontal Fragmentation:** Splits a global relation into subsets of rows via selection ($\sigma_p(R)$, e.g., Branch = 'Delhi').
- **Vertical Fragmentation:** Splits a global relation into subsets of columns via projection ($\pi_{cols}(R)$, always retaining the primary key for lossless reconstruction).
- **Hybrid/Mixed Fragmentation:** Combines horizontal and vertical splits across distributed sites.
- **Data Replication:** Stores identical copies of a relation/fragment at multiple network nodes (Full vs. Partial replication), improving read availability and fault tolerance at the expense of higher update synchronization overhead.

</div>

> **🗓️ Asked In Papers:** [Dec 2025 (Q5(d))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q058: Explain the features of Document-based NoSQL databases with an example :id=q058

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Core Model:** Stores semi-structured records as self-describing documents (JSON, BSON, or XML) grouped into collections (analogous to tables, without rigid schemas).
- **Key Features:** Embedded nested sub-documents and arrays (avoiding multi-table joins), unique _id identifier per document, dynamic per-document fields, secondary indexing, and native horizontal sharding.
- **Example (MongoDB):**JSON{ "_id": "S01", "name": "Riya", "courses": ["MCS-207", "MCS-208"] }

**📝 Example PQP Question (Dec 2025 Q1(h)):**

What are the features of 'Document-based' NoSQL database? Explain with the help of an example. (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Core Model:** Stores semi-structured records as self-describing documents (JSON, BSON, or XML) grouped into collections (analogous to tables, without rigid schemas).
- **Key Features:** Embedded nested sub-documents and arrays (avoiding multi-table joins), unique _id identifier per document, dynamic per-document fields, secondary indexing, and native horizontal sharding.
- **Example (MongoDB):**JSON{ "_id": "S01", "name": "Riya", "courses": ["MCS-207", "MCS-208"] }

</div>

> **🗓️ Asked In Papers:** [Dec 2025 (Q1(h))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q059: Write a short note on Graph-based NoSQL databases :id=q059

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Core Model:** Represents entities as Nodes (Vertices) with key-value properties, and relationships as directed, typed Edges (also carrying properties).
- **Strengths:** Index-free adjacency—traversing multi-hop connections runs in constant time per hop rather than requiring expensive recursive SQL JOINs.
- **Use Cases & Examples:** Social networks (Friend-of-Friend), fraud ring detection, recommendation engines, and knowledge graphs; implemented in Neo4j (Cypher query language) and Amazon Neptune.

**📝 Example PQP Question (Dec 2025 Q5(c)):**

Write short notes on the following: (c) Graph-based NoSQL databases (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Core Model:** Represents entities as Nodes (Vertices) with key-value properties, and relationships as directed, typed Edges (also carrying properties).
- **Strengths:** Index-free adjacency—traversing multi-hop connections runs in constant time per hop rather than requiring expensive recursive SQL JOINs.
- **Use Cases & Examples:** Social networks (Friend-of-Friend), fraud ring detection, recommendation engines, and knowledge graphs; implemented in Neo4j (Cypher query language) and Amazon Neptune.

</div>

> **🗓️ Asked In Papers:** [Dec 2025 (Q5(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q060: Write a short note on Knowledge Databases :id=q060

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Definition:** Systems integrating traditional DBMS data management with Artificial Intelligence / Knowledge Representation (rules, facts, ontologies, and semantic networks).
- **Architecture:** Combines an Extensional Database (stored factual tuples), an Intensional Database (deductive IF-THEN rules), and an Inference Engine capable of deriving implicit facts from stored knowledge (Deductive DBs / Datalog).
- **Applications:** Medical expert diagnostic systems, automated legal/compliance reasoning, and semantic enterprise search.

**📝 Example PQP Question (Jun 2025 Q5(b)):**

Write short notes on any four of the following: (b) Knowledge databases (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** Systems integrating traditional DBMS data management with Artificial Intelligence / Knowledge Representation (rules, facts, ontologies, and semantic networks).
- **Architecture:** Combines an Extensional Database (stored factual tuples), an Intensional Database (deductive IF-THEN rules), and an Inference Engine capable of deriving implicit facts from stored knowledge (Deductive DBs / Datalog).
- **Applications:** Medical expert diagnostic systems, automated legal/compliance reasoning, and semantic enterprise search.

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q5(b))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q061: Write a short note on Object-Relational Database Systems (ORDBMS) :id=q061

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Definition:** Hybrid DBMS extending the relational model with object-oriented capabilities (standardized in SQL:1999/SQL:2003), bridging RDBMS query power and OODBMS modeling richness.
- **Key Features:** User-defined complex data types (ROW, ARRAY), table/type inheritance (UNDER), Object IDs and REF pointers, and stored methods/triggers—while preserving SQL querying, ACID transactions, and backward compatibility with flat tables (e.g., PostgreSQL, Oracle Object Option).

**📝 Example PQP Question (Dec 2024 Q5(a)):**

Write short notes on any four of the following ; (a) Object-relational database system (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** Hybrid DBMS extending the relational model with object-oriented capabilities (standardized in SQL:1999/SQL:2003), bridging RDBMS query power and OODBMS modeling richness.
- **Key Features:** User-defined complex data types (ROW, ARRAY), table/type inheritance (UNDER), Object IDs and REF pointers, and stored methods/triggers—while preserving SQL querying, ACID transactions, and backward compatibility with flat tables (e.g., PostgreSQL, Oracle Object Option).

</div>

> **🗓️ Asked In Papers:** [Dec 2024 (Q5(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q062: Explain Object Definition Language (ODL) in the context of OODBMS/ORDBMS :id=q062

⚪ **Low Priority** • **1x (4 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Definition:** The standardized schema-definition language (from the ODMG specification) used to define object classes, attributes, relationships, and operation signatures independently of any specific programming language.
- **Syntax Elements:** class, extent (set of all instances), key, attribute, relationship ... inverse, and method prototypes:SQLclass Student (extent Students key roll_no) {
    attribute string roll_no;
    attribute string name;
    relationship set<Course> enrolled_in inverse Course::students;
};

**📝 Example PQP Question (Dec 2022 Q5(a)(iii)):**

Explain the following in the context of object oriented and object relational database management systems : (iii) Object definition language (4 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** The standardized schema-definition language (from the ODMG specification) used to define object classes, attributes, relationships, and operation signatures independently of any specific programming language.
- **Syntax Elements:** class, extent (set of all instances), key, attribute, relationship ... inverse, and method prototypes:SQLclass Student (extent Students key roll_no) {
    attribute string roll_no;
    attribute string name;
    relationship set<Course> enrolled_in inverse Course::students;
};

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q5(a)(iii))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore')
