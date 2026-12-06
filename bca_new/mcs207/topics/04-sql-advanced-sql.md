# 04. SQL and Advanced SQL

> **Syllabus Units:** Block 2 Units 7–9 | **Rank:** #4 | **Frequency Score:** 112.0 marks | **Coverage:** 10/10 (100%) | **Importance:** Very High
> **Coverage:** 6 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q031: Write SQL SELECT, JOIN, GROUP BY, ORDER BY, and aggregate queries for a given relational schema :id=q031

🔴 **Very High Priority** • **8x (66 marks)** • *Coding (SQL)*

**💡 Concept in Simple Words:**

Multi-table SQL queries combine `JOIN` (to link tables), `WHERE` (to filter rows), `GROUP BY` + aggregates (`COUNT`, `SUM`, `AVG`, `MAX`) to summarize groups, and `ORDER BY` to sort results.

**📝 Example PQP Question (Jun 2025 Q1(b)):**

Consider the following relations, where key attributes are underlined : (8 marks)Member (memberID, name, phone) (key: memberID)Library (book_id, Title, first_author) (key: book_id)Issue (memberID, book_id, date_of_issue) (key: memberID, book_id)Write the SQL commands for the following queries on the relations given above :
(i) Find the phone number of member(s) whose name is 'Rakesh Jain'.
(ii) Find the title of all the books issued to a member whose ID is 'M001'.
(iii) Count the number of books issued to each member.
(iv) List all the books in the alphabetical order of book title.

<div class="q-example-answer">

**✅ Answer:**

```sql
-- (i) Find the phone number of member(s) whose name is 'Rakesh Jain'
SELECT phone
FROM Member
WHERE name = 'Rakesh Jain';

-- (ii) Find the title of all the books issued to a member whose ID is 'M001'
SELECT L.Title
FROM Library L
JOIN Issue I ON L.book_id = I.book_id
WHERE I.memberID = 'M001';

-- (iii) Count the number of books issued to each member
SELECT memberID, COUNT(book_id) AS books_issued
FROM Issue
GROUP BY memberID;

-- (iv) List all the books in the alphabetical order of book title
SELECT *
FROM Library
ORDER BY Title ASC;
```

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q1(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2022 (Q1(b))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2022 (Q1(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2023 (Q1(b))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Dec 2023 (Q1(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Dec 2024 (Q1(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Jun 2025 (Q1(b))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Dec 2025 (Q2(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q032: Explain SQL/DDL features and the CREATE TABLE command (or three DDL commands) with an example :id=q032

🟠 **High Priority** • **4x (21 marks)** • *Coding (SQL) / Theory*

**💡 Concept in Simple Words:**

SQL DDL (`CREATE TABLE`, `ALTER`, `DROP`) defines the skeleton of your tables, enforcing `PRIMARY KEY` uniqueness and `FOREIGN KEY` parent-child links.

**📝 Example PQP Question (Jun 2025 Q3(c)):**

What is SQL? List the important features of SQL. Explain the CREATE TABLE command with the help of an example. (6 marks)

<div class="q-example-answer">

**✅ Answer:**

- **SQL:** Structured Query Language—the standard declarative language for defining, querying, and controlling relational databases.
- **Important Features:** Non-procedural (specify *what*, not *how*), unified DDL/DML/DCL, rich joins & aggregates, view support, and portability across RDBMS engines.
- **`CREATE TABLE` Example:**
```sql
CREATE TABLE Student (
    roll_no INT PRIMARY KEY,
    name    VARCHAR(50) NOT NULL,
    dept_id INT,
    FOREIGN KEY (dept_id) REFERENCES Department(dept_id)
);
```

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q2(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Dec 2023 (Q4(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Jun 2025 (Q3(c))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Dec 2025 (Q1(d))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q033: Explain views in DBMS, how views differ from tables, updatability with GROUP BY, and advantages of views :id=q033

🟡 **Medium Priority** • **1x (8 marks)** • *Theory / Comparison*

**💡 Concept in Simple Words:**

A **Table** physically stores rows on disk, while a **View** is a saved virtual `SELECT` query that acts like a window—great for security and simplicity, though views with `GROUP BY` or `DISTINCT` cannot be updated directly.

**📝 Example PQP Question (Jun 2026 Q3(a)):**

What are views in DBMS ? How do views differ from tables in DBMS? Can we perform insert, delete and modify operations, if the view contains group by clause ? Justify. Also, give advantages of views. (8 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Views:** A **View** is a virtual table whose contents are dynamically derived from a stored `SELECT` query (`CREATE VIEW v_name AS SELECT ...`).
2. **Views vs. Tables:** Tables physically store rows on disk; Views store only the query definition (no separate data copy).
3. **Modifying a View with `GROUP BY`:** **No**—`INSERT`, `UPDATE`, and `DELETE` are **not allowed** on views containing `GROUP BY` (or `DISTINCT`, `HAVING`, aggregates), because each aggregated summary row corresponds to multiple base rows, making reverse mapping ambiguous.
4. **Advantages:** Row/column-level security, logical data independence, and simplification of complex joins.

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q3(a))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q034: Explain four Data Manipulation Language (DML) commands in SQL with suitable examples :id=q034

🟡 **Medium Priority** • **1x (8 marks)** • *Coding (SQL) / Theory*

**💡 Concept in Simple Words:**

SQL DML (`SELECT`, `INSERT`, `UPDATE`, `DELETE`) lets you read and modify table data, with `WHERE` targeting specific rows and `JOIN` combining related tables.

**📝 Example PQP Question (Jun 2024 Q2(b)):**

Explain any FOUR (4) commands of DML with suitable example for each command. (8 marks)

<div class="q-example-answer">

**✅ Answer:**

```sql
-- 1. INSERT: Add a new row
INSERT INTO Student (roll_no, name, branch)
VALUES (101, 'Asha', 'BCA');

-- 2. SELECT: Retrieve filtered rows
SELECT roll_no, name FROM Student WHERE branch = 'BCA';

-- 3. UPDATE: Modify existing rows
UPDATE Student SET branch = 'MCA' WHERE roll_no = 101;

-- 4. DELETE: Remove specific rows
DELETE FROM Student WHERE roll_no = 101;
```

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore')

---

### Q035: Explain nested queries (subqueries) in SQL with an example :id=q035

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer / Coding (SQL)*

**💡 Concept in Simple Words:**

A **Nested Query** puts one `SELECT` inside another (e.g., using `IN`, `EXISTS`, or `> ALL`) so the inner query's result feeds the outer query's filter.

**📝 Example PQP Question (Jun 2025 Q5(f)):**

Write short notes on any four of the following: (f) Nested queries in SQL (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** A **Nested Query (Subquery)** is a `SELECT` statement embedded inside the `WHERE`, `FROM`, or `HAVING` clause of an outer SQL query.
- **Common Operators:** `IN`, `NOT IN`, `EXISTS`, `ANY`, `ALL`, and scalar comparisons (`=`, `>`).
- **Example (Find employees earning above the company average):**
```sql
SELECT emp_name, salary
FROM Employee
WHERE salary > (SELECT AVG(salary) FROM Employee);
```

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q5(f))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q036: Differentiate between Stored Procedures and Triggers :id=q036

⚪ **Low Priority** • **1x (4 marks)** • *Comparison*

**💡 Concept in Simple Words:**

A **Stored Procedure** is a reusable SQL function you call explicitly (`CALL`), whereas a **Trigger** is an automatic event listener that fires on its own whenever an `INSERT`, `UPDATE`, or `DELETE` happens.

**📝 Example PQP Question (Jun 2026 Q3(b)(i)):**

Differentiate between : (i) Stored Procedures and Triggers. (4 marks)

<div class="q-example-answer">

**✅ Answer:**

| Feature | Stored Procedure | Trigger |
| :--- | :--- | :--- |
| **Invocation** | Called **explicitly** by user/app (`CALL proc_name()`). | Fires **automatically** on `INSERT`, `UPDATE`, or `DELETE` events. |
| **Parameters** | Accepts `IN`, `OUT`, `INOUT` parameters. | Takes **no** direct parameters (uses `OLD` / `NEW` row aliases). |
| **Transaction Control** | May contain `COMMIT`/`ROLLBACK`. | Cannot issue `COMMIT`/`ROLLBACK` directly in most RDBMSs. |
| **Primary Use** | Reusable business logic & batch jobs. | Auditing, enforcing complex integrity rules, cascading checks. |

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q3(b)(i))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')
