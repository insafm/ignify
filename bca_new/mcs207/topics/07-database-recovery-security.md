# 07. Database Recovery and Security

> **Syllabus Units:** Block 3 Unit 11 | **Rank:** #7 | **Frequency Score:** 102.0 marks | **Coverage:** 10/10 (100%) | **Importance:** High
> **Coverage:** 8 canonical questions from 10 TEE papers (Dec 2021 – Jun 2026), strictly sorted by exam frequency.

---

## ❓ Question Bank & Canonical Answers

### Q063: Explain log-based recovery techniques and the purpose of log files in database recovery with an example :id=q063

🔴 **Very High Priority** • **5x (34 marks)** • *Theory*

**💡 Concept in Simple Words:**

- **Purpose of Log File:** An append-only sequence of records stored on stable non-volatile storage recording every update before it modifies disk pages (Write-Ahead Logging / WAL).
- **Log Record Types:** <Ti, start>, <Ti, X, V_old, V_new> (update record), <Ti, commit>, <Ti, abort>.
- **Deferred Update (NO-UNDO / REDO):** Delays disk writes until COMMIT; after crash, simply REDO committed transactions and ignore uncommitted ones.
- **Immediate Update (UNDO / REDO):** Allows disk writes before commit; after crash, UNDO uncommitted transactions (V_old backward) and REDO committed transactions (V_new forward).
- **Example:** If log contains <T1, start>, <T1, A, 500, 400>, <T1, commit>, <T2, start>, <T2, B, 200, 300> before crash, recovery REDOs T1 (A=400) and UNDOs T2 (B=200).

**📝 Example PQP Question (Jun 2026 Q4(b)):**

What is recovery in databases? Briefly discuss. Explain log based recovery with suitable example. (8 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Purpose of Log File:** An append-only sequence of records stored on stable non-volatile storage recording every update before it modifies disk pages (Write-Ahead Logging / WAL).
- **Log Record Types:** <Ti, start>, <Ti, X, V_old, V_new> (update record), <Ti, commit>, <Ti, abort>.
- **Deferred Update (NO-UNDO / REDO):** Delays disk writes until COMMIT; after crash, simply REDO committed transactions and ignore uncommitted ones.
- **Immediate Update (UNDO / REDO):** Allows disk writes before commit; after crash, UNDO uncommitted transactions (V_old backward) and REDO committed transactions (V_new forward).
- **Example:** If log contains <T1, start>, <T1, A, 500, 400>, <T1, commit>, <T2, start>, <T2, B, 200, 300> before crash, recovery REDOs T1 (A=400) and UNDOs T2 (B=200).

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q3(b))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2022 (Q4(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Dec 2024 (Q4(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore'), [Dec 2025 (Q1(f))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore'), [Jun 2026 (Q4(b))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q064: Explain checkpoints and their role in database recovery :id=q064

🟠 **High Priority** • **4x (15 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Problem Solved:** Without checkpoints, crash recovery would have to scan the entire transaction log from the beginning of time, taking hours.
- **Checkpoint Procedure:** Periodically, the DBMS (1) suspends new transaction starts or writes, (2) flushes all modified buffer pages and log records to disk, and (3) writes <checkpoint L> to the log (where L is the list of currently active transactions).
- **Recovery Benefit:** After a crash, the recovery manager only scans backward to the most recent <checkpoint L>, ignoring all transactions that committed before that checkpoint, dramatically cutting recovery time.

**📝 Example PQP Question (Jun 2026 Q5(b)):**

Write short notes on following : (b) Role of checkpoints in Recovery (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Problem Solved:** Without checkpoints, crash recovery would have to scan the entire transaction log from the beginning of time, taking hours.
- **Checkpoint Procedure:** Periodically, the DBMS (1) suspends new transaction starts or writes, (2) flushes all modified buffer pages and log records to disk, and (3) writes <checkpoint L> to the log (where L is the list of currently active transactions).
- **Recovery Benefit:** After a crash, the recovery manager only scans backward to the most recent <checkpoint L>, ignoring all transactions that committed before that checkpoint, dramatically cutting recovery time.

</div>

> **🗓️ Asked In Papers:** [Dec 2022 (Q1(c)(iii))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore'), [Jun 2023 (Q4(a)(iv))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Jun 2025 (Q5(e))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore'), [Jun 2026 (Q5(b))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q065: Explain and compare Backward Recovery and Forward Recovery with diagrams :id=q065

🟠 **High Priority** • **3x (15 marks)** • *Theory / Comparison*

**💡 Concept in Simple Words:**

- **Backward Recovery (UNDO):** Reverses uncommitted or erroneous updates by scanning the log backward from the crash point and restoring pre-transaction before-images (V_old). Used when transactions abort or remain incomplete at crash time.
- **Forward Recovery (REDO):** Reapplies committed updates starting from a valid backup or checkpoint forward using after-images (V_new). Used for committed transactions whose dirty buffers had not flushed to disk at crash, or after media failure restoring from backup + log.
- **Key Contrast:** Backward recovery moves the DB back to an earlier consistent state (UNDO uncommitted work); Forward recovery brings an older backup/checkpoint forward to the latest committed state (REDO committed work).

**📝 Example PQP Question (Jun 2025 Q4(c)):**

Explain the concept of backward recovery and forward recovery with the help of a diagram for each. (6 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Backward Recovery (UNDO):** Reverses uncommitted or erroneous updates by scanning the log backward from the crash point and restoring pre-transaction before-images (V_old). Used when transactions abort or remain incomplete at crash time.
- **Forward Recovery (REDO):** Reapplies committed updates starting from a valid backup or checkpoint forward using after-images (V_new). Used for committed transactions whose dirty buffers had not flushed to disk at crash, or after media failure restoring from backup + log.
- **Key Contrast:** Backward recovery moves the DB back to an earlier consistent state (UNDO uncommitted work); Forward recovery brings an older backup/checkpoint forward to the latest committed state (REDO committed work).

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q4(a)(iii))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Jun 2024 (Q4(b))](/bca_new/mcs207/pqp/MCS-207_June_2024.pdf ':ignore'), [Jun 2025 (Q4(c))](/bca_new/mcs207/pqp/MCS-207_June_2025.pdf ':ignore')

---

### Q066: Explain database authorisation and READ, INSERT, and UPDATE privileges on data items :id=q066

🟡 **Medium Priority** • **2x (9 marks)** • *Theory*

**💡 Concept in Simple Words:**

- **Authorisation Concept:** Security mechanism verifying which authenticated users/roles are permitted to perform specific operations on database objects (GRANT / REVOKE in SQL).
- **READ (SELECT) Privilege:** Allows reading tuples/columns without modifying data (e.g., GRANT SELECT ON Student TO advisor;).
- **INSERT Privilege:** Allows adding new tuples to a relation (cannot modify or delete existing rows unless separately authorized).
- **UPDATE Privilege:** Allows modifying values of existing tuples (can be scoped to specific columns, e.g., GRANT UPDATE(grade) ON Enrollment TO faculty;).

**📝 Example PQP Question (Dec 2025 Q4(b)):**

Explain the following authorisations on data items in a database system :
(i) READ
(ii) INSERT
(iii) UPDATE (6 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Authorisation Concept:** Security mechanism verifying which authenticated users/roles are permitted to perform specific operations on database objects (GRANT / REVOKE in SQL).
- **READ (SELECT) Privilege:** Allows reading tuples/columns without modifying data (e.g., GRANT SELECT ON Student TO advisor;).
- **INSERT Privilege:** Allows adding new tuples to a relation (cannot modify or delete existing rows unless separately authorized).
- **UPDATE Privilege:** Allows modifying values of existing tuples (can be scoped to specific columns, e.g., GRANT UPDATE(grade) ON Enrollment TO faculty;).

</div>

> **🗓️ Asked In Papers:** [Jun 2023 (Q4(a)(v))](/bca_new/mcs207/pqp/MCS-207_June_2023.pdf ':ignore'), [Dec 2025 (Q4(b))](/bca_new/mcs207/pqp/MCS-207_Dec_2025.pdf ':ignore')

---

### Q067: Explain database security and the basic model of database access control :id=q067

🟡 **Medium Priority** • **2x (9 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Database Security:** Protecting databases against unauthorized disclosure, alteration, or destruction using authentication, access control, encryption, views, and audit trails.
- **Discretionary Access Control (DAC):** Owners grant/revoke explicit privileges (GRANT ... WITH GRANT OPTION) via an access matrix mapping Subjects, Objects, and Rights.
- **Mandatory Access Control (MAC):** Classifies data objects and user clearances into security levels (Top Secret, Confidential, Public) enforcing "no read up, no write down".
- **Role-Based Access Control (RBAC):** Assigns permissions to organizational roles rather than individual users.

**📝 Example PQP Question (Dec 2024 Q5(e)):**

Write short notes on any four of the following ; (e) Basic model of database access control (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Database Security:** Protecting databases against unauthorized disclosure, alteration, or destruction using authentication, access control, encryption, views, and audit trails.
- **Discretionary Access Control (DAC):** Owners grant/revoke explicit privileges (GRANT ... WITH GRANT OPTION) via an access matrix mapping Subjects, Objects, and Rights.
- **Mandatory Access Control (MAC):** Classifies data objects and user clearances into security levels (Top Secret, Confidential, Public) enforcing "no read up, no write down".
- **Role-Based Access Control (RBAC):** Assigns permissions to organizational roles rather than individual users.

</div>

> **🗓️ Asked In Papers:** [Jun 2022 (Q5(e))](/bca_new/mcs207/pqp/MCS-207_June_2022.pdf ':ignore'), [Dec 2024 (Q5(e))](/bca_new/mcs207/pqp/MCS-207_Dec_2024.pdf ':ignore')

---

### Q068: Explain what Data Recovery is, why it is needed, and how it is performed with an example :id=q068

🟡 **Medium Priority** • **2x (8 marks)** • *Theory*

**💡 Concept in Simple Words:**

- **Definition:** The process of restoring a database to its most recent consistent, transaction-committed state after hardware, software, or human failures—preserving Atomicity and Durability.
- **Recovery Mechanisms:** (1) Shadow Paging (maintaining a clean shadow page table alongside current page table), (2) Log-Based Recovery (UNDO/REDO with WAL), and (3) Periodic Backups + Archival Logs for media crashes.
- **Example:** If power fails mid-transfer after debiting Acc_A (500 → 400) before crediting Acc_B, log recovery uses <T1, Acc_A, 500, 400> to restore Acc_A = 500.

**📝 Example PQP Question (Dec 2021 Q4(a)):**

What is Data Recovery ? How can it be performed? Explain with the help of an example. (6 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Definition:** The process of restoring a database to its most recent consistent, transaction-committed state after hardware, software, or human failures—preserving Atomicity and Durability.
- **Recovery Mechanisms:** (1) Shadow Paging (maintaining a clean shadow page table alongside current page table), (2) Log-Based Recovery (UNDO/REDO with WAL), and (3) Periodic Backups + Archival Logs for media crashes.
- **Example:** If power fails mid-transfer after debiting Acc_A (500 → 400) before crediting Acc_B, log recovery uses <T1, Acc_A, 500, 400> to restore Acc_A = 500.

</div>

> **🗓️ Asked In Papers:** [Dec 2021 (Q4(a))](/bca_new/mcs207/pqp/MCS-207_Dec_2021.pdf ':ignore'), [Dec 2022 (Q1(c)(iv))](/bca_new/mcs207/pqp/MCS-207_Dec_2022.pdf ':ignore')

---

### Q069: Differentiate between database security and data integrity and explain their relationship :id=q069

🟡 **Medium Priority** • **2x (8 marks)** • *Short Answer / Comparison*

**💡 Concept in Simple Words:**

- **Relationship:** Both protect the trustworthiness of data, and security acts as a prerequisite for integrity (if malicious users bypass security, integrity rules can be subverted).DimensionDatabase SecurityData IntegrityPrimary ThreatMalicious or unauthorized access, theft, or sabotageAccidental errors, invalid inputs, concurrency bugs, crashesEnforcement ToolsAuthentication, GRANT/REVOKE, encryption, firewallsPRIMARY KEY, FOREIGN KEY, CHECK, NOT NULL, ACIDCore Question"Who is allowed to access or modify this data?""Is the stored data accurate, valid, and consistent?"

**📝 Example PQP Question (Jun 2026 Q5(c)):**

Write short notes on following : (c) Relationship between Database security and Integrity (5 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Relationship:** Both protect the trustworthiness of data, and security acts as a prerequisite for integrity (if malicious users bypass security, integrity rules can be subverted).DimensionDatabase SecurityData IntegrityPrimary ThreatMalicious or unauthorized access, theft, or sabotageAccidental errors, invalid inputs, concurrency bugs, crashesEnforcement ToolsAuthentication, GRANT/REVOKE, encryption, firewallsPRIMARY KEY, FOREIGN KEY, CHECK, NOT NULL, ACIDCore Question"Who is allowed to access or modify this data?""Is the stored data accurate, valid, and consistent?"

</div>

> **🗓️ Asked In Papers:** [Dec 2023 (Q1(e))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore'), [Jun 2026 (Q5(c))](/bca_new/mcs207/pqp/MCS-207_June_2026.pdf ':ignore')

---

### Q070: Explain different kinds of failures that a transaction encounters during execution :id=q070

⚪ **Low Priority** • **1x (4 marks)** • *Short Answer*

**💡 Concept in Simple Words:**

- **Transaction Failure:** Logical errors (invalid input, division by zero, ROLLBACK) or system-initiated aborts (deadlock victim selection).
- **System Crash (Volatile Memory Loss):** Power outage or OS/DBMS bug wipes RAM buffers while non-volatile disk storage survives.
- **Disk / Media Failure:** Head crash or sector corruption destroys physical disk blocks (requires backup + archive logs).
- **Communication / Network Failure:** Dropped packets or link partitioning in distributed transactions.

**📝 Example PQP Question (Dec 2023 Q1(d)):**

Explain different kinds of failures that a transaction program encounters during execution. (4 marks)

<div class="q-example-answer">

**✅ Answer:**

- **Transaction Failure:** Logical errors (invalid input, division by zero, ROLLBACK) or system-initiated aborts (deadlock victim selection).
- **System Crash (Volatile Memory Loss):** Power outage or OS/DBMS bug wipes RAM buffers while non-volatile disk storage survives.
- **Disk / Media Failure:** Head crash or sector corruption destroys physical disk blocks (requires backup + archive logs).
- **Communication / Network Failure:** Dropped packets or link partitioning in distributed transactions.

</div>

> **🗓️ Asked In Papers:** [Dec 2023 (Q1(d))](/bca_new/mcs207/pqp/MCS-207_Dec_2023.pdf ':ignore')
