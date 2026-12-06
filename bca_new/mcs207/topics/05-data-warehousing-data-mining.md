# 05. Data Warehousing and Data Mining

> **Syllabus Units:** Block 4 Unit 14 | **Rank:** #5 | **Frequency Score:** 107.5 marks | **Coverage:** 10/10 (100%) | **Importance:** High
> **Coverage:** 13 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q037: Explain Data Warehousing, its key characteristics, and basic features :id=q037

🟠 **High Priority** • **4x (16.5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

Your live app database handles today's transactions; a **Data Warehouse** is the historical, read-only archive built for analytics—defined by four traits: Subject-Oriented, Integrated, Time-Variant, and Non-Volatile.

**📝 Example PQP Question (Dec 2024 Q5(b)):**

Write short notes on any four of the following ; (b) Data warehouse and its characteristics (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition (W.H. Inmon):** A **Data Warehouse (DW)** is a central repository of historical, cleaned, and integrated data designed for decision support and OLAP analytics rather than day-to-day transactions.
- **Four Key Characteristics:**
  1. **Subject-Oriented:** Organized around major business subjects (`Sales`, `Customers`, `Products`) rather than operational applications.
  2. **Integrated:** Consolidates heterogeneous sources with consistent naming, units, and encoding.
  3. **Time-Variant:** Stores historical snapshots over long horizons (5–10+ years) tagged with time keys.
  4. **Non-Volatile:** Data is loaded via ETL and queried read-only (no routine row-level updates or deletes).

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q5(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2023 (Q1(d)(ii))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Jun 2024 (Q5(iv))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Dec 2024 (Q5(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q038: Explain classification in the context of data mining :id=q038

🟠 **High Priority** • **4x (15 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

**Classification** is supervised learning: you train a model on past labeled examples (like 'Spam' vs. 'Not Spam') so it can automatically assign a category to new records.

**📝 Example PQP Question (Dec 2025 Q5(b)):**

Write short notes on the following: (b) Classification in the context of data mining (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** **Classification** is a **supervised** data mining task that learns a model (classifier) from labeled training data to predict a **discrete class label** for unseen records.
- **Two-Step Process:**
  1. **Model Construction (Training):** An algorithm learns classification rules/decision boundaries from a training dataset with known class labels.
  2. **Model Usage (Testing & Prediction):** Accuracy is evaluated on a test set, and the model is applied to classify new records.
- **Algorithms & Examples:** Decision Trees (ID3/C4.5), Naïve Bayes, SVM, $k$-NN—e.g., predicting bank loan risk as `Low Risk` vs. `High Risk` from income and credit history.

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q1(d)(iii))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Dec 2024 (Q1(d)(iii))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Jun 2025 (Q5(d))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Dec 2025 (Q5(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q039: Explain Data Mining, its usefulness for an organization, and how it differs from Knowledge Discovery (KDD) :id=q039

🟠 **High Priority** • **3x (13 marks)** • *Short Answer / Comparison*

**💡 Concept in Simple Words:**

**KDD** is the complete end-to-end pipeline from raw data to insights (cleaning, transforming, mining, interpreting), while **Data Mining** is the core algorithmic pattern-finding step inside KDD.

**📝 Example PQP Question (Jun 2025 Q1(d)):**

What is data mining? How is data mining useful for an organisation? How is data mining different from knowledge discovery ? (4 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Data Mining:** The automated process of discovering hidden, valid, novel, and actionable patterns, correlations, or trends from large datasets.
2. **Organizational Value:** Enables customer churn prediction, targeted marketing, fraud detection, and credit-risk scoring.
3. **Data Mining vs. Knowledge Discovery (KDD):**
   - **KDD** is the complete end-to-end iterative process: `Selection → Preprocessing/Cleaning → Transformation → Data Mining → Interpretation/Evaluation`.
   - **Data Mining** is specifically the core algorithmic step within KDD that extracts patterns from transformed data.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q5(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Dec 2024 (Q5(d))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Jun 2025 (Q1(d))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q040: Explain and differentiate Data Mining and Data Warehousing, and describe how a Data Warehouse relates to DBMS :id=q040

🟡 **Medium Priority** • **2x (12 marks)** • *Theory / Comparison*

**💡 Concept in Simple Words:**

**Data Warehousing** is building and organizing the clean historical data repository; **Data Mining** is running algorithms on that repository to discover hidden patterns and predictions.

**📝 Example PQP Question (Jun 2022 Q1(d)):**

Explain the terms Data Mining and Data Warehousing. How is data warehousing related to database management system ? (8 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Data Warehousing:** Building and maintaining a subject-oriented, integrated, time-variant, non-volatile repository of historical data for OLAP decision support.
2. **Data Mining:** Applying statistical and machine-learning algorithms (classification, clustering, association rules) on large datasets to discover hidden patterns and predictions.
3. **Relationship to DBMS:** Traditional RDBMSs handle day-to-day **OLTP** (insert/update/delete); Data Warehouses extract, clean, and consolidate data *from* operational DBMSs via **ETL** into multidimensional structures (Star/Snowflake) optimized for read-heavy **OLAP** queries.

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q1(d))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2022 (Q1(d)(ii))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore')

---

### Q041: Explain the components, processes, and life cycle of a Data Warehouse with a diagram :id=q041

🟡 **Medium Priority** • **2x (10 marks)** • *Diagram / Theory*

**💡 Concept in Simple Words:**

Building a Data Warehouse follows a lifecycle from gathering business requirements and designing Star/Snowflake schemas to running ETL pipelines and deploying OLAP reports.

**📝 Example PQP Question (Jun 2026 Q5(d)):**

Write short notes on following : (d) Data warehousing life cycle (5 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Requirement Analysis & Planning:** Define business goals, KPIs, and reporting needs with stakeholders.
2. **Data Modeling & Schema Design:** Design conceptual/logical **Star or Snowflake** schemas (Fact & Dimension tables).
3. **ETL Design & Implementation:** Build Extract, Transform, and Load pipelines from operational sources.
4. **Physical Implementation & Indexing:** Create tables, partitions, and bitmap/join indexes for OLAP speed.
5. **BI/OLAP Deployment & Maintenance:** Roll out dashboards/cubes, monitor query performance, and schedule incremental refreshes.

</div>

> **🗓️ Asked In Papers:** [Dec 2023 (Q1(f))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Jun 2026 (Q5(d))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q042: Explain Star schema and Snowflake schema in a Data Warehouse with examples :id=q042

🟡 **Medium Priority** • **2x (10 marks)** • *Short Answer / Comparison*

**💡 Concept in Simple Words:**

Both put a central Fact Table in the middle: a **Star Schema** keeps surrounding dimension tables flat (faster queries), while a **Snowflake Schema** normalizes dimensions into sub-tables (saves space, more joins).

**📝 Example PQP Question (Jun 2025 Q5(c)):**

Write short notes on any four of the following: (c) Star and snowflake schema in the context of data warehouse (5 marks)

<div class="q-example-answer">

**✅ Answer:**

| Feature | Star Schema | Snowflake Schema |
| :--- | :--- | :--- |
| **Structure** | Central **Fact Table** surrounded by **denormalized** single-level Dimension tables. | Dimension tables are **normalized** into hierarchical sub-tables. |
| **Joins & Speed** | Fewer joins $\implies$ **faster** OLAP query performance. | More joins $\implies$ slightly slower queries. |
| **Storage** | Higher redundancy in dimension tables. | Lower redundancy; easier dimension maintenance. |
| **Example** | `Sales_Fact` $\to$ `Product(pid, name, category)` | `Sales_Fact` $\to$ `Product(pid, cat_id)` $\to$ `Category(cat_id, name)` |

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q5(c))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Dec 2025 (Q1(g))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q043: Explain the multi-dimensional data model of a Data Warehouse with an example :id=q043

🟡 **Medium Priority** • **2x (8.5 marks)** • *Theory*

**💡 Concept in Simple Words:**

**ETL (Extract, Transform, Load)** pulls raw data from different sources, cleans and standardizes formats/units, and loads it into the Data Warehouse.

**📝 Example PQP Question (Dec 2022 Q5(b)):**

Explain the concept of multi-dimensional data in data warehouse, with the help of an example. (6 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Multidimensional Data Model:** Organizes data as **Data Cubes** consisting of numeric **Measures** (facts) indexed by **Dimensions** (`Time`, `Product`, `Location`).
- **Example:** A 3D `Sales` cube with dimensions `(Item, Quarter, City)` stores `Revenue` in each cell. Analysts use **Roll-up** (city $\to$ country), **Drill-down** (quarter $\to$ month), **Slice** (`Quarter = Q1`), and **Dice** (`Item ∈ {Laptop, Phone} AND City = Delhi`).

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q5(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Dec 2024 (Q1(d)(ii))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q044: Explain classification and clustering in the context of data mining :id=q044

⚪ **Low Priority** • **1x (6 marks)** • *Theory*

**💡 Concept in Simple Words:**

**Clustering** is unsupervised learning: unlike classification, there are no predefined labels—the algorithm groups similar items together naturally (like customer segments).

**📝 Example PQP Question (Dec 2022 Q5(c)):**

Explain the concept of classification and clustering in the context of data mining. (6 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Classification (Supervised):** Uses **labeled** training data to learn a model that assigns new records to predefined discrete classes (e.g., Decision Tree classifying email as `Spam` or `Ham`).
- **Clustering (Unsupervised):** Works on **unlabeled** data to group similar objects into natural clusters—maximizing intra-cluster similarity and minimizing inter-cluster similarity (e.g., $k$-Means grouping customers by spending behavior).

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q5(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore')

---

### Q045: Compare and contrast Dimensional table and Fact table with an example :id=q045

⚪ **Low Priority** • **1x (4 marks)** • *Comparison*

**💡 Concept in Simple Words:**

A **Fact Table** holds the numeric measurements you want to sum or average (like `Sales_Amount`), while **Dimension Tables** hold the descriptive context (`Who`, `What`, `Where`, `When`).

**📝 Example PQP Question (Jun 2023 Q5(c)):**

Compare and contrast the features of the following with the help of an example : (c) Dimensional table and fact table (4 marks)

<div class="q-example-answer">

**✅ Answer:**

| Feature | Fact Table | Dimension Table |
| :--- | :--- | :--- |
| **Purpose** | Stores quantitative **numeric measures** of a business event. | Stores **descriptive attributes** for filtering and grouping. |
| **Keys** | Composite PK made of FKs referencing dimension tables. | Single-attribute surrogate/primary key. |
| **Row Count** | Very large (millions/billions of rows). | Much smaller (hundreds/thousands of rows). |
| **Example** | `Sales_Fact(Time_ID, Prod_ID, Units_Sold, Revenue)` | `Product_Dim(Prod_ID, Name, Category, Brand)` |

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q5(c))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore')

---

### Q046: Compare and contrast Classification and Clustering in the context of data mining :id=q046

⚪ **Low Priority** • **1x (4 marks)** • *Comparison*

**💡 Concept in Simple Words:**

**Classification** sorts new items into *known* labeled buckets (supervised), whereas **Clustering** discovers *unknown* natural groupings from scratch (unsupervised).

**📝 Example PQP Question (Jun 2023 Q5(b)):**

Compare and contrast the features of the following with the help of an example : (b) Classification and clustering in the context of data mining (4 marks)

<div class="q-example-answer">

**✅ Answer:**

| Feature | Classification | Clustering |
| :--- | :--- | :--- |
| **Learning Type** | **Supervised** (requires labeled training data). | **Unsupervised** (no predefined class labels). |
| **Goal** | Assign new instances to known categories. | Discover natural groups based on similarity. |
| **Algorithms** | Decision Trees (ID3), Naïve Bayes, SVM. | $k$-Means, Hierarchical Clustering, DBSCAN. |
| **Example** | Labeling loan applicants `Approve`/`Reject`. | Segmenting shoppers into behavioral clusters. |

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q5(b))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore')

---

### Q047: Compare and contrast Operational data and Data Warehouse data :id=q047

⚪ **Low Priority** • **1x (4 marks)** • *Comparison*

**💡 Concept in Simple Words:**

**Operational (OLTP)** databases store current, fast-changing daily transactions; **Data Warehouses (OLAP)** store historical, read-only summaries for management decisions.

**📝 Example PQP Question (Jun 2023 Q5(d)):**

Compare and contrast the features of the following with the help of an example : (d) Operational data and data of a data warehouse (4 marks)

<div class="q-example-answer">

**✅ Answer:**

| Feature | Operational Data (OLTP) | Data Warehouse Data (OLAP) |
| :--- | :--- | :--- |
| **Purpose** | Day-to-day transaction processing. | Historical analysis & decision support. |
| **Time Horizon** | Current / real-time data. | Historical (5–10+ years). |
| **Volatility** | Frequently inserted, updated, deleted. | **Non-volatile** (append/read-only). |
| **Schema** | Normalized (3NF/BCNF) to avoid anomalies. | Denormalized (Star/Snowflake) for fast reads. |
| **Example** | Live ATM withdrawal table. | 5-year quarterly branch revenue warehouse. |

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q5(d))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore')

---

### Q048: Explain clustering in the context of data mining :id=q048

⚪ **Low Priority** • **1x (2.5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

A **Data Cube** lets analysts slice and dice warehouse metrics across multiple dimensions at once (e.g., Sales by `Product × Region × Quarter`) using roll-up and drill-down.

**📝 Example PQP Question (Jun 2023 Q1(d)(iv)):**

Explain the basic features of the following : (iv) Clustering in the context of data mining (2.5 marks out of 10)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** **Clustering** is an unsupervised data mining technique that partitions an unlabeled dataset into groups (clusters) such that objects within a cluster are highly similar to each other and dissimilar to objects in other clusters.
- **Key Features:** No predefined class labels; uses distance metrics (Euclidean, Manhattan); common methods include **Partitioning** ($k$-Means), **Hierarchical**, and **Density-based** (DBSCAN).

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q1(d)(iv))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore')

---

### Q049: Explain the ETL process of a Data Warehouse :id=q049

⚪ **Low Priority** • **1x (2 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

**Association Rule Mining** finds 'items bought together' patterns (like `{Bread} → {Butter}`) measured by **Support** (how often) and **Confidence** (how reliable).

**📝 Example PQP Question (Jun 2025 Q1(e)(ii)):**

Explain the following terms in the context of advanced database management systems: (ii) ETL process of data warehouse (2 marks out of 6)

<div class="q-example-answer">

**✅ Answer:**

- **ETL (Extract, Transform, Load):** The data integration pipeline that populates a Data Warehouse:
  1. **Extract:** Pulls raw data from heterogeneous sources (RDBMSs, CSVs, logs).
  2. **Transform:** Cleans missing/duplicate values, standardizes formats/units, and applies business rules in a staging area.
  3. **Load:** Writes the cleansed data into the warehouse's Fact and Dimension tables (initial load + periodic incremental loads).

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q1(e)(ii))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')
