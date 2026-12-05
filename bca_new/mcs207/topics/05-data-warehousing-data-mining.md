# 05. Data Warehousing and Data Mining

> **Syllabus Units:** Block 4 Unit 14 | **Rank:** #5 | **Frequency Score:** 107.5 marks | **Coverage:** 10/10 (100%) | **Importance:** High
> **Coverage:** 13 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q037: Explain Data Warehousing, its key characteristics, and basic features :id=q037

🟠 **High Priority** • **4x (16.5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Definition (Inmon):** A central repository of integrated historical data collected from multiple heterogeneous operational sources to support strategic decision-making (OLAP).
- **Subject-Oriented:** Organized around major business subjects (Sales, Customer, Product) rather than daily applications.
- **Integrated:** Applies consistent naming conventions, units, and encoding across disparate source databases.
- **Time-Variant:** Stores historical snapshots over long horizons (5–10 years) keyed by time.
- **Non-Volatile:** Data is loaded via batch ETL and read-only for analysis—never updated/deleted in real time.

**📝 Example PQP Question (Dec 2024 Q5(b)):**

Write short notes on any four of the following ; (b) Data warehouse and its characteristics (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition (Inmon):** A central repository of integrated historical data collected from multiple heterogeneous operational sources to support strategic decision-making (OLAP).
- **Subject-Oriented:** Organized around major business subjects (Sales, Customer, Product) rather than daily applications.
- **Integrated:** Applies consistent naming conventions, units, and encoding across disparate source databases.
- **Time-Variant:** Stores historical snapshots over long horizons (5–10 years) keyed by time.
- **Non-Volatile:** Data is loaded via batch ETL and read-only for analysis—never updated/deleted in real time.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q5(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2023 (Q1(d)(ii))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Jun 2024 (Q5(iv))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Dec 2024 (Q5(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q038: Explain classification in the context of data mining :id=q038

🟠 **High Priority** • **4x (15 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Definition:** A supervised learning data mining technique that assigns data items to predefined categorical target classes based on labeled training data.
- **Two-Step Process:** (1) Model Construction (Training) — algorithms learn classification rules/decision boundaries from labeled tuples ((CreditScore, Income) → LoanRisk: High/Low), and (2) Model Usage (Testing/Prediction) — evaluates accuracy on unseen test data and classifies new records.
- **Common Algorithms & Uses:** Decision Trees (ID3/C4.5), Naive Bayes, Support Vector Machines, and Neural Networks; used in fraud detection, medical diagnosis, and credit scoring.

**📝 Example PQP Question (Dec 2025 Q5(b)):**

Write short notes on the following: (b) Classification in the context of data mining (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** A supervised learning data mining technique that assigns data items to predefined categorical target classes based on labeled training data.
- **Two-Step Process:** (1) Model Construction (Training) — algorithms learn classification rules/decision boundaries from labeled tuples ((CreditScore, Income) → LoanRisk: High/Low), and (2) Model Usage (Testing/Prediction) — evaluates accuracy on unseen test data and classifies new records.
- **Common Algorithms & Uses:** Decision Trees (ID3/C4.5), Naive Bayes, Support Vector Machines, and Neural Networks; used in fraud detection, medical diagnosis, and credit scoring.

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q1(d)(iii))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Dec 2024 (Q1(d)(iii))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Jun 2025 (Q5(d))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Dec 2025 (Q5(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q039: Explain Data Mining, its usefulness for an organization, and how it differs from Knowledge Discovery (KDD) :id=q039

🟠 **High Priority** • **3x (13 marks)** • *Short Answer / Comparison*

**💡 Concept in Simple Words:**

- **Data Mining Definition:** Automated extraction of non-trivial, previously unknown, and actionable patterns, correlations, and trends from large datasets using statistical and machine learning algorithms.
- **Organizational Value:** Enables customer segmentation, market-basket analysis (Association Rules), churn prediction, and fraud detection.
- **Data Mining vs. KDD:** KDD (Knowledge Discovery in Databases) is the entire end-to-end pipeline (Data Cleaning → Integration → Selection → Transformation → Data Mining → Pattern Evaluation → Knowledge Presentation), whereas Data Mining is strictly the single algorithmic core step within KDD that discovers patterns from transformed data.

**📝 Example PQP Question (Jun 2025 Q1(d)):**

What is data mining? How is data mining useful for an organisation? How is data mining different from knowledge discovery ? (4 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Data Mining Definition:** Automated extraction of non-trivial, previously unknown, and actionable patterns, correlations, and trends from large datasets using statistical and machine learning algorithms.
- **Organizational Value:** Enables customer segmentation, market-basket analysis (Association Rules), churn prediction, and fraud detection.
- **Data Mining vs. KDD:** KDD (Knowledge Discovery in Databases) is the entire end-to-end pipeline (Data Cleaning → Integration → Selection → Transformation → Data Mining → Pattern Evaluation → Knowledge Presentation), whereas Data Mining is strictly the single algorithmic core step within KDD that discovers patterns from transformed data.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q5(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Dec 2024 (Q5(d))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Jun 2025 (Q1(d))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q040: Explain and differentiate Data Mining and Data Warehousing, and describe how a Data Warehouse relates to DBMS :id=q040

🟡 **Medium Priority** • **2x (12 marks)** • *Theory / Comparison*

**💡 Concept in Simple Words:**

DimensionData WarehousingData MiningPrimary GoalConsolidate, clean, and store historical multi-source data for OLAP reportingDiscover hidden patterns, predictions, and associations from large datasetsRoleInfrastructure / storage foundationAnalytical / algorithmic pattern extraction processTechniquesETL, Star/Snowflake schemas, Roll-up/Drill-downClassification, Clustering, Association RulesRelation of DW to DBMS: A traditional operational DBMS (OLTP) manages day-to-day normalized transactions (INSERT/UPDATE/DELETE), whereas a Data Warehouse (OLAP) is built atop DBMS/storage engines to integrate and archive snapshots extracted from multiple OLTP DBMSs for complex analytical queries.

**📝 Example PQP Question (Jun 2022 Q1(d)):**

Explain the terms Data Mining and Data Warehousing. How is data warehousing related to database management system ? (8 marks)

<div class="q-example-answer">

**✅ Answer:**

DimensionData WarehousingData MiningPrimary GoalConsolidate, clean, and store historical multi-source data for OLAP reportingDiscover hidden patterns, predictions, and associations from large datasetsRoleInfrastructure / storage foundationAnalytical / algorithmic pattern extraction processTechniquesETL, Star/Snowflake schemas, Roll-up/Drill-downClassification, Clustering, Association RulesRelation of DW to DBMS: A traditional operational DBMS (OLTP) manages day-to-day normalized transactions (INSERT/UPDATE/DELETE), whereas a Data Warehouse (OLAP) is built atop DBMS/storage engines to integrate and archive snapshots extracted from multiple OLTP DBMSs for complex analytical queries.

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q1(d))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2022 (Q1(d)(ii))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore')

---

### Q041: Explain the components, processes, and life cycle of a Data Warehouse with a diagram :id=q041

🟡 **Medium Priority** • **2x (10 marks)** • *Diagram / Theory*

**💡 Concept in Simple Words:**

- **Architecture & Components:** (1) Operational Data Sources (external files, ERP/OLTP DBs) → (2) Data Staging / ETL Layer (Extract, Transform, Clean, Load) → (3) Enterprise Data Warehouse & Metadata Repository (raw data, summary data, data marts) → (4) OLAP Engine & Front-End Tools (reporting, dashboards, data mining).
- **DW Life Cycle (Jun 2026 Q5(d)):** Iterative cycle covering (1) Requirements & Scope Definition, (2) Architectural & Dimensional Modeling (Star/Snowflake), (3) ETL Design & Physical Implementation, (4) BI/OLAP Deployment, and (5) Ongoing Maintenance, Growth, and Metadata Management.

**📝 Example PQP Question (Jun 2026 Q5(d)):**

Write short notes on following : (d) Data warehousing life cycle (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Architecture & Components:** (1) Operational Data Sources (external files, ERP/OLTP DBs) → (2) Data Staging / ETL Layer (Extract, Transform, Clean, Load) → (3) Enterprise Data Warehouse & Metadata Repository (raw data, summary data, data marts) → (4) OLAP Engine & Front-End Tools (reporting, dashboards, data mining).
- **DW Life Cycle (Jun 2026 Q5(d)):** Iterative cycle covering (1) Requirements & Scope Definition, (2) Architectural & Dimensional Modeling (Star/Snowflake), (3) ETL Design & Physical Implementation, (4) BI/OLAP Deployment, and (5) Ongoing Maintenance, Growth, and Metadata Management.

</div>

> **🗓️ Asked In Papers:** [Dec 2023 (Q1(f))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Jun 2026 (Q5(d))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q042: Explain Star schema and Snowflake schema in a Data Warehouse with examples :id=q042

🟡 **Medium Priority** • **2x (10 marks)** • *Short Answer / Comparison*

**💡 Concept in Simple Words:**

- **Star Schema:** A central Fact Table (e.g., Fact_Sales(Time_ID, Prod_ID, Store_ID, Revenue, Qty)) directly linked to denormalized Dimension Tables (Dim_Product(Prod_ID, Name, Category, Brand)), forming a star shape. Fast queries (fewer joins), slight dimension redundancy.
- **Snowflake Schema:** Normalizes dimension tables into multiple hierarchical sub-tables (e.g., Dim_Product links to Dim_Category and Dim_Brand). Saves storage space and prevents dimension update anomalies, at the cost of extra join overhead.

**📝 Example PQP Question (Jun 2025 Q5(c)):**

Write short notes on any four of the following: (c) Star and snowflake schema in the context of data warehouse (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Star Schema:** A central Fact Table (e.g., Fact_Sales(Time_ID, Prod_ID, Store_ID, Revenue, Qty)) directly linked to denormalized Dimension Tables (Dim_Product(Prod_ID, Name, Category, Brand)), forming a star shape. Fast queries (fewer joins), slight dimension redundancy.
- **Snowflake Schema:** Normalizes dimension tables into multiple hierarchical sub-tables (e.g., Dim_Product links to Dim_Category and Dim_Brand). Saves storage space and prevents dimension update anomalies, at the cost of extra join overhead.

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q5(c))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Dec 2025 (Q1(g))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q043: Explain the multi-dimensional data model of a Data Warehouse with an example :id=q043

🟡 **Medium Priority** • **2x (8.5 marks)** • *Theory*

**💡 Concept in Simple Words:**

- **Core Concept:** Models analytical data as an $n$-dimensional Data Cube composed of Dimensions (perspectives such as Time, Product, Location) and numeric Measures/Facts (Units_Sold, Sales_Amount).
- **OLAP Operations:** Roll-up (aggregate up a hierarchy, e.g., Day → Quarter), Drill-down (navigate to finer granularity), Slice (fix one dimension, e.g., Quarter = Q1), Dice (select a sub-cube across multiple dimensions), and Pivot (rotate axes).

**📝 Example PQP Question (Dec 2022 Q5(b)):**

Explain the concept of multi-dimensional data in data warehouse, with the help of an example. (6 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Core Concept:** Models analytical data as an $n$-dimensional Data Cube composed of Dimensions (perspectives such as Time, Product, Location) and numeric Measures/Facts (Units_Sold, Sales_Amount).
- **OLAP Operations:** Roll-up (aggregate up a hierarchy, e.g., Day → Quarter), Drill-down (navigate to finer granularity), Slice (fix one dimension, e.g., Quarter = Q1), Dice (select a sub-cube across multiple dimensions), and Pivot (rotate axes).

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q5(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Dec 2024 (Q1(d)(ii))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q044: Explain classification and clustering in the context of data mining :id=q044

⚪ **Low Priority** • **1x (6 marks)** • *Theory*

**💡 Concept in Simple Words:**

- **Classification (Supervised):** Learns a mapping from attributes to predefined class labels using labeled training samples (e.g., Decision Trees predicting Loan_Approved = Yes/No).
- **Clustering (Unsupervised):** Partitions unlabeled data objects into groups (clusters) such that intra-cluster similarity is maximized and inter-cluster similarity is minimized (e.g., $k$-Means grouping retail shoppers into behavioral segments).

**📝 Example PQP Question (Dec 2022 Q5(c)):**

Explain the concept of classification and clustering in the context of data mining. (6 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Classification (Supervised):** Learns a mapping from attributes to predefined class labels using labeled training samples (e.g., Decision Trees predicting Loan_Approved = Yes/No).
- **Clustering (Unsupervised):** Partitions unlabeled data objects into groups (clusters) such that intra-cluster similarity is maximized and inter-cluster similarity is minimized (e.g., $k$-Means grouping retail shoppers into behavioral segments).

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q5(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore')

---

### Q045: Compare and contrast Dimensional table and Fact table with an example :id=q045

⚪ **Low Priority** • **1x (4 marks)** • *Comparison*

**💡 Concept in Simple Words:**

FeatureFact TableDimension TableContentsNumeric business measures/metrics (Sales_Amt, Qty) + foreign keysDescriptive textual/contextual attributes (Prod_Name, City, Month)Primary KeyComposite PK formed by FKs of linked dimension tablesSingle surrogate/natural PK (Prod_ID)Table ShapeNarrow (few columns) and very deep (millions/billions of rows)Wide (many descriptive columns) and shallow (thousands of rows)ExampleFact_Sales(Time_ID, Prod_ID, Revenue)Dim_Product(Prod_ID, Name, Category)

**📝 Example PQP Question (Jun 2023 Q5(c)):**

Compare and contrast the features of the following with the help of an example : (c) Dimensional table and fact table (4 marks)

<div class="q-example-answer">

**✅ Answer:**

FeatureFact TableDimension TableContentsNumeric business measures/metrics (Sales_Amt, Qty) + foreign keysDescriptive textual/contextual attributes (Prod_Name, City, Month)Primary KeyComposite PK formed by FKs of linked dimension tablesSingle surrogate/natural PK (Prod_ID)Table ShapeNarrow (few columns) and very deep (millions/billions of rows)Wide (many descriptive columns) and shallow (thousands of rows)ExampleFact_Sales(Time_ID, Prod_ID, Revenue)Dim_Product(Prod_ID, Name, Category)

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q5(c))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore')

---

### Q046: Compare and contrast Classification and Clustering in the context of data mining :id=q046

⚪ **Low Priority** • **1x (4 marks)** • *Comparison*

**💡 Concept in Simple Words:**

FeatureClassificationClusteringLearning ParadigmSupervised (requires labeled training data)Unsupervised (no predefined class labels)ObjectiveAssign new instances to known discrete classesDiscover natural groupings based on similarity/distanceCommon AlgorithmsDecision Trees, Naive Bayes, SVM$k$-Means, Hierarchical Clustering, DBSCANExampleClassifying incoming emails as Spam vs. Not SpamGrouping customers into discovered purchasing segments

**📝 Example PQP Question (Jun 2023 Q5(b)):**

Compare and contrast the features of the following with the help of an example : (b) Classification and clustering in the context of data mining (4 marks)

<div class="q-example-answer">

**✅ Answer:**

FeatureClassificationClusteringLearning ParadigmSupervised (requires labeled training data)Unsupervised (no predefined class labels)ObjectiveAssign new instances to known discrete classesDiscover natural groupings based on similarity/distanceCommon AlgorithmsDecision Trees, Naive Bayes, SVM$k$-Means, Hierarchical Clustering, DBSCANExampleClassifying incoming emails as Spam vs. Not SpamGrouping customers into discovered purchasing segments

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q5(b))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore')

---

### Q047: Compare and contrast Operational data and Data Warehouse data :id=q047

⚪ **Low Priority** • **1x (4 marks)** • *Comparison*

**💡 Concept in Simple Words:**

DimensionOperational Data (OLTP)Data Warehouse Data (OLAP)PurposeRun daily business operations (ATM, Billing)Strategic analytics, forecasting, executive BIData CurrencyCurrent, real-time valuesHistorical, time-stamped snapshotsVolatilityFrequently updated (INSERT, UPDATE, DELETE)Non-volatile (batch-loaded, read-only queries)Schema DesignNormalized (3NF) to avoid update anomaliesDenormalized (Star/Snowflake) for fast read aggregation

**📝 Example PQP Question (Jun 2023 Q5(d)):**

Compare and contrast the features of the following with the help of an example : (d) Operational data and data of a data warehouse (4 marks)

<div class="q-example-answer">

**✅ Answer:**

DimensionOperational Data (OLTP)Data Warehouse Data (OLAP)PurposeRun daily business operations (ATM, Billing)Strategic analytics, forecasting, executive BIData CurrencyCurrent, real-time valuesHistorical, time-stamped snapshotsVolatilityFrequently updated (INSERT, UPDATE, DELETE)Non-volatile (batch-loaded, read-only queries)Schema DesignNormalized (3NF) to avoid update anomaliesDenormalized (Star/Snowflake) for fast read aggregation

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q5(d))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore')

---

### Q048: Explain clustering in the context of data mining :id=q048

⚪ **Low Priority** • **1x (2.5 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Definition:** Unsupervised data mining task that groups unlabeled objects into clusters so objects within a cluster are highly similar to one another and dissimilar to objects in other clusters.
- **Example:** Using $k$-Means clustering on customer age and spending score to identify distinct target marketing segments.

**📝 Example PQP Question (Jun 2023 Q1(d)(iv)):**

Explain the basic features of the following : (iv) Clustering in the context of data mining (2.5 marks out of 10)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** Unsupervised data mining task that groups unlabeled objects into clusters so objects within a cluster are highly similar to one another and dissimilar to objects in other clusters.
- **Example:** Using $k$-Means clustering on customer age and spending score to identify distinct target marketing segments.

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q1(d)(iv))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore')

---

### Q049: Explain the ETL process of a Data Warehouse :id=q049

⚪ **Low Priority** • **1x (2 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **E — Extract:** Pulls raw data from heterogeneous operational databases, flat files, and APIs.
- **T — Transform:** Cleans nulls/duplicates, standardizes formats (e.g., date/currency units), and derives calculated business metrics in a staging area.
- **L — Load:** Writes cleansed, conformed data into Data Warehouse fact and dimension tables on a scheduled batch cadence.

**📝 Example PQP Question (Jun 2025 Q1(e)(ii)):**

Explain the following terms in the context of advanced database management systems: (ii) ETL process of data warehouse (2 marks out of 6)

<div class="q-example-answer">

**✅ Answer:**

- **E — Extract:** Pulls raw data from heterogeneous operational databases, flat files, and APIs.
- **T — Transform:** Cleans nulls/duplicates, standardizes formats (e.g., date/currency units), and derives calculated business metrics in a staging area.
- **L — Load:** Writes cleansed, conformed data into Data Warehouse fact and dimension tables on a scheduled batch cadence.

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q1(e)(ii))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')
