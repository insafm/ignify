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

1. **Definition:** A **Trie** (derived from *reTRIEval*) is a multi-way tree-based prefix retrieval data structure used for fast storage and searching of string keys (or bit keys in binary tries).
2. **Main Characteristics:**
   - **Common Prefix Sharing:** All descendants of a node share a common prefix corresponding to the path from the root to that node.
   - **Edge-Labeled Characters:** Edges represent individual characters (or bits), and a node's position in the tree encodes the key rather than storing the full key inside the node.
   - **Fast Prefix & String Search:** Lookup uses depth-first traversal along character edges, achieving $O(L)$ time where $L$ is the length of the key—independent of the total number of stored words $N$.
3. **Example (`{"car", "cat", "dog"}`):**
```text
        (root)
        /    \
       c      d
      /        \
     a          o
    / \          \
   r*  t*         g*   (* = end-of-word marker)
```

</div>

> **🗓️ Asked In Papers:** [Jun 2024 (Q4(a))](/bca_new/mcs208/pqp/MCS-208_June_2024.pdf ':ignore')
