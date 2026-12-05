# 04. SQL and Advanced SQL

> **Syllabus Units:** Block 2 Units 7–9 | **Rank:** #4 | **Frequency Score:** 112.0 marks | **Coverage:** 10/10 (100%) | **Importance:** Very High
> **Coverage:** 6 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q031: Write SQL SELECT, JOIN, GROUP BY, ORDER BY, and aggregate queries for a given relational schema :id=q031

🔴 **Very High Priority** • **8x (66 marks)** • *Coding (SQL)*

**💡 Concept in Simple Words:**

- **Filter & Sort (WHERE, ORDER BY):** Filter rows (WHERE duration > 1, WHERE pincode = '110001') and sort output (ORDER BY name ASC or ORDER BY fee ASC).
- **Aggregation & Grouping (COUNT, SUM, AVG, MAX):** Use SELECT COUNT(*) FROM Course; for totals or SELECT memberID, COUNT(book_id) FROM Issue GROUP BY memberID; for per-group counts.
- **Multi-Table Joins (JOIN ... ON):** Connect foreign keys across schemas (Member JOIN Issue ON Member.memberID = Issue.memberID JOIN Library ON Issue.book_id = Library.book_id).
- **Model Solutions for Jun 2025 Q1(b) (Member, Library, Issue):**SQL-- (i) Phone number of member(s) named 'Rakesh Jain'
SELECT phone FROM Member WHERE name = 'Rakesh Jain';

-- (ii) Title of all books issued to member 'M001'
SELECT L.Title FROM Library L
JOIN Issue I ON L.book_id = I.book_id
WHERE I.memberID = 'M001';

-- (iii) Count of books issued to each member
SELECT memberID, COUNT(book_id) AS total_books
FROM Issue GROUP BY memberID;

-- (iv) List all books in alphabetical order of book title
SELECT * FROM Library ORDER BY Title ASC;

**📝 Example PQP Question (Jun 2025 Q1(b)):**

Consider the following relations, where key attributes are underlined : (8 marks)Member (memberID, name, phone) (key: memberID)Library (book_id, Title, first_author) (key: book_id)Issue (memberID, book_id, date_of_issue) (key: memberID, book_id)Write the SQL commands for the following queries on the relations given above :
(i) Find the phone number of member(s) whose name is 'Rakesh Jain'.
(ii) Find the title of all the books issued to a member whose ID is 'M001'.
(iii) Count the number of books issued to each member.
(iv) List all the books in the alphabetical order of book title.

<div class="q-example-answer">

**✅ Answer:**

- **Filter & Sort (WHERE, ORDER BY):** Filter rows (WHERE duration > 1, WHERE pincode = '110001') and sort output (ORDER BY name ASC or ORDER BY fee ASC).
- **Aggregation & Grouping (COUNT, SUM, AVG, MAX):** Use SELECT COUNT(*) FROM Course; for totals or SELECT memberID, COUNT(book_id) FROM Issue GROUP BY memberID; for per-group counts.
- **Multi-Table Joins (JOIN ... ON):** Connect foreign keys across schemas (Member JOIN Issue ON Member.memberID = Issue.memberID JOIN Library ON Issue.book_id = Library.book_id).
- **Model Solutions for Jun 2025 Q1(b) (Member, Library, Issue):**SQL-- (i) Phone number of member(s) named 'Rakesh Jain'
SELECT phone FROM Member WHERE name = 'Rakesh Jain';

-- (ii) Title of all books issued to member 'M001'
SELECT L.Title FROM Library L
JOIN Issue I ON L.book_id = I.book_id
WHERE I.memberID = 'M001';

-- (iii) Count of books issued to each member
SELECT memberID, COUNT(book_id) AS total_books
FROM Issue GROUP BY memberID;

-- (iv) List all books in alphabetical order of book title
SELECT * FROM Library ORDER BY Title ASC;

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q1(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Jun 2022 (Q1(b))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2022 (Q1(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2023 (Q1(b))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Dec 2023 (Q1(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Dec 2024 (Q1(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Jun 2025 (Q1(b))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Dec 2025 (Q2(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q032: Explain SQL/DDL features and the CREATE TABLE command (or three DDL commands) with an example :id=q032

🟠 **High Priority** • **4x (21 marks)** • *Coding (SQL) / Theory*

**💡 Concept in Simple Words:**

- **SQL & DDL Purpose:** Structured Query Language (SQL) is the standard declarative language for relational databases. Data Definition Language (DDL) defines, modifies, and removes database schemas and integrity constraints (CREATE, ALTER, DROP, TRUNCATE).
- **CREATE TABLE Example:** Defines columns, data types, and PRIMARY KEY / FOREIGN KEY / CHECK constraints:SQLCREATE TABLE Student (
    enrol_no   VARCHAR(12) PRIMARY KEY,
    name       VARCHAR(50) NOT NULL,
    p_code     VARCHAR(10),
    age        INT CHECK (age >= 17),
    FOREIGN KEY (p_code) REFERENCES Programme(p_code)
);
Other DDL Commands (Dec 2023 Q4(c)): ALTER TABLE Student ADD email VARCHAR(60); modifies table structure, and DROP TABLE Student; permanently removes the table structure and data.

**📝 Example PQP Question (Jun 2025 Q3(c)):**

What is SQL? List the important features of SQL. Explain the CREATE TABLE command with the help of an example. (6 marks)

<div class="q-example-answer">

**✅ Answer:**

- **SQL & DDL Purpose:** Structured Query Language (SQL) is the standard declarative language for relational databases. Data Definition Language (DDL) defines, modifies, and removes database schemas and integrity constraints (CREATE, ALTER, DROP, TRUNCATE).
- **CREATE TABLE Example:** Defines columns, data types, and PRIMARY KEY / FOREIGN KEY / CHECK constraints:SQLCREATE TABLE Student (
    enrol_no   VARCHAR(12) PRIMARY KEY,
    name       VARCHAR(50) NOT NULL,
    p_code     VARCHAR(10),
    age        INT CHECK (age >= 17),
    FOREIGN KEY (p_code) REFERENCES Programme(p_code)
);
Other DDL Commands (Dec 2023 Q4(c)): ALTER TABLE Student ADD email VARCHAR(60); modifies table structure, and DROP TABLE Student; permanently removes the table structure and data.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q2(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Dec 2023 (Q4(c))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Jun 2025 (Q3(c))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Dec 2025 (Q1(d))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q033: Explain views in DBMS, how views differ from tables, updatability with GROUP BY, and advantages of views :id=q033

🟡 **Medium Priority** • **1x (8 marks)** • *Theory / Comparison*

**💡 Concept in Simple Words:**

- **Views vs. Tables:** A table stores persistent physical rows on disk; a view (CREATE VIEW v AS SELECT ...) is a virtual table defined by a stored SQL query that dynamically fetches data from base tables without duplicating storage.
- **DML on Views Containing GROUP BY:** No. You cannot perform INSERT, UPDATE, or DELETE on a view containing GROUP BY (or aggregates/DISTINCT/HAVING) because each view row summarizes multiple underlying base-table rows, making reverse mapping to individual base rows ambiguous.
- **Advantages of Views:** (1) Security/Access Control (expose selected columns/rows while hiding sensitive columns like salary), (2) Logical Data Independence (shield applications from base-table splits), and (3) Query Simplification (encapsulate complex multi-table joins).

**📝 Example PQP Question (Jun 2026 Q3(a)):**

What are views in DBMS ? How do views differ from tables in DBMS? Can we perform insert, delete and modify operations, if the view contains group by clause ? Justify. Also, give advantages of views. (8 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Views vs. Tables:** A table stores persistent physical rows on disk; a view (CREATE VIEW v AS SELECT ...) is a virtual table defined by a stored SQL query that dynamically fetches data from base tables without duplicating storage.
- **DML on Views Containing GROUP BY:** No. You cannot perform INSERT, UPDATE, or DELETE on a view containing GROUP BY (or aggregates/DISTINCT/HAVING) because each view row summarizes multiple underlying base-table rows, making reverse mapping to individual base rows ambiguous.
- **Advantages of Views:** (1) Security/Access Control (expose selected columns/rows while hiding sensitive columns like salary), (2) Logical Data Independence (shield applications from base-table splits), and (3) Query Simplification (encapsulate complex multi-table joins).

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q3(a))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q034: Explain four Data Manipulation Language (DML) commands in SQL with suitable examples :id=q034

🟡 **Medium Priority** • **1x (8 marks)** • *Coding (SQL) / Theory*

**💡 Concept in Simple Words:**

- **DML Purpose:** Manages and manipulates records inside existing database tables (INSERT, SELECT, UPDATE, DELETE):SQL-- 1. INSERT: Add new tuple(s)
INSERT INTO Student VALUES ('S01', 'Asha', 'MCA');

-- 2. SELECT: Retrieve matching tuples
SELECT name FROM Student WHERE p_code = 'MCA';

-- 3. UPDATE: Modify existing attribute values
UPDATE Account SET balance = balance + 500 WHERE acc_no = 101;

-- 4. DELETE: Remove specified tuples
DELETE FROM Student WHERE enrol_no = 'S01';

**📝 Example PQP Question (Jun 2024 Q2(b)):**

Explain any FOUR (4) commands of DML with suitable example for each command. (8 marks)

<div class="q-example-answer">

**✅ Answer:**

- **DML Purpose:** Manages and manipulates records inside existing database tables (INSERT, SELECT, UPDATE, DELETE):SQL-- 1. INSERT: Add new tuple(s)
INSERT INTO Student VALUES ('S01', 'Asha', 'MCA');

-- 2. SELECT: Retrieve matching tuples
SELECT name FROM Student WHERE p_code = 'MCA';

-- 3. UPDATE: Modify existing attribute values
UPDATE Account SET balance = balance + 500 WHERE acc_no = 101;

-- 4. DELETE: Remove specified tuples
DELETE FROM Student WHERE enrol_no = 'S01';

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q2(b))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore')

---

### Q035: Explain nested queries (subqueries) in SQL with an example :id=q035

⚪ **Low Priority** • **1x (5 marks)** • *Short Answer / Coding (SQL)*

**💡 Concept in Simple Words:**

- **Definition:** A query embedded inside the WHERE, FROM, or HAVING clause of another SQL query (outer query).
- **Types:** Non-correlated subquery (inner query runs once independently, e.g., with IN, =, ANY, ALL) and Correlated subquery (inner query references outer table columns and executes once per outer row, e.g., with EXISTS).SQLSELECT account_number FROM Account
WHERE balance = (SELECT MAX(balance) FROM Account);

**📝 Example PQP Question (Jun 2025 Q5(f)):**

Write short notes on any four of the following: (f) Nested queries in SQL (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** A query embedded inside the WHERE, FROM, or HAVING clause of another SQL query (outer query).
- **Types:** Non-correlated subquery (inner query runs once independently, e.g., with IN, =, ANY, ALL) and Correlated subquery (inner query references outer table columns and executes once per outer row, e.g., with EXISTS).SQLSELECT account_number FROM Account
WHERE balance = (SELECT MAX(balance) FROM Account);

</div>

> **🗓️ Asked In Papers:** [Jun 2025 (Q5(f))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q036: Differentiate between Stored Procedures and Triggers :id=q036

⚪ **Low Priority** • **1x (4 marks)** • *Comparison*

**💡 Concept in Simple Words:**

DimensionStored ProcedureTriggerInvocationExplicitly invoked by user/application (CALL proc_name())Implicitly/automatically fired by DBMS on INSERT, UPDATE, or DELETE eventsParameters & ReturnAccepts IN, OUT, INOUT parameters; can return result setsTakes no parameters and returns no valuesTransaction ControlCan execute COMMIT and ROLLBACK inside bodyTypically cannot issue COMMIT/ROLLBACK directlyPrimary UseReusable business logic, batch processing, securityAuditing changes, enforcing complex integrity rules automatically

**📝 Example PQP Question (Jun 2026 Q3(b)(i)):**

Differentiate between : (i) Stored Procedures and Triggers. (4 marks)

<div class="q-example-answer">

**✅ Answer:**

DimensionStored ProcedureTriggerInvocationExplicitly invoked by user/application (CALL proc_name())Implicitly/automatically fired by DBMS on INSERT, UPDATE, or DELETE eventsParameters & ReturnAccepts IN, OUT, INOUT parameters; can return result setsTakes no parameters and returns no valuesTransaction ControlCan execute COMMIT and ROLLBACK inside bodyTypically cannot issue COMMIT/ROLLBACK directlyPrimary UseReusable business logic, batch processing, securityAuditing changes, enforcing complex integrity rules automatically

</div>

> **🗓️ Asked In Papers:** [Jun 2026 (Q3(b)(i))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')
