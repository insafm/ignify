# 12. Tries (Advanced Data Structures)

> **Syllabus Unit:** Block 4 Unit 11 | **Rank:** #12 | **Frequency Score:** 10 marks | **Coverage:** 1/10 (10%) | **Importance:** Low
> **Coverage:** 1 canonical question (`Q074`) from 10 TEE papers (Dec 2021 – Jun 2026).

---

## ❓ Question Bank & Canonical Answers

### Q074: Define Tries and list their main characteristics :id=q074

⚪ **Low Priority** • **1x (10 marks)** • *Theory / Long Answer*

**💡 Concept in Simple Words:**
A Trie (from *reTRIEval*) stores words character by character along tree edges so words sharing a prefix (like `cat` and `car`) share the same path down from the root, making prefix lookup $O(\text{word length})$.

**📝 Example PQP Question (Jun 2024 Q4(a)):**

What are Tries? List the main characteristics of tries. (10 marks)

<div class="q-example-answer">

**✅ Answer:**

1. **Definition:** Tree-based prefix retrieval structure used for fast searching of string keys (or bit keys in binary tries).
2. **Main Characteristics:**
   - **Characteristic 1:** Child nodes of any node share a **common prefix**.
   - **Characteristic 2:** Edges represent individual characters/bits and the node position encodes the key.
   - **Characteristic 3:** String search uses depth-first traversal along character edges, achieving $O(n)$ average complexity in key length $n$.

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q4(a))](/bca_new/mcs208/pqp/MCS-208_June_2024.pdf ':ignore')
