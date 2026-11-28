# Practical 11: Propositional Logic & First-Order Knowledge Inference

## 1. Syllabus Objective
> Represent a real-world problem using propositional logic or first-order logic and perform logical inference to derive conclusions using an AI reasoning approach.

---

## 2. Learning Outcomes
- Formulate real-world knowledge into Propositional and First-Order Logic Horn clauses.
- Implement Forward Chaining using the Modus Ponens inference rule.
- Convert propositional sentences to Conjunctive Normal Form (CNF).
- Perform formal Resolution Refutation proofs using SymPy to prove theorems.

---

## 3. Simple Explanation
Logic is the language of rigorous deduction. Given factual premises (e.g. 'Ravi completed Python' and 'Ravi completed Discrete Math') and rules ('If completed Python and Math, then Eligible for AI'), an AI reasoning engine applies formal rules like Modus Ponens to prove new conclusions without ambiguity.

---

## 4. Why Do We Need It?
Statistical models like deep learning can hallucinate or fail on strict rules. Logic inference guarantees that if the premises are true, the derived conclusions are mathematically certain.

---

## 5. Real-Life Example
University Academic Prerequisite Verification: An automated university registration portal checks whether a student can enroll in Advanced AI. It formally proves eligibility by verifying prerequisite course completions, accumulated credit thresholds, and tuition status.

---

## 6. Where Do We Use It?
- University Prerequisite & Degree Audit Systems
- Legal Compliance & Contract Verification Systems
- Hardware & Microprocessor Formal Circuit Verification
- Semantic Web & Knowledge Graph Reasoning (OWL, Ontologies)

---

## 7. Python Libraries
| Library | Type | Purpose |
|---|---|---|
| `sympy` | External | Symbolic Boolean logic, CNF conversion, and satisfiability checking for resolution refutation. |
| `Standard Python` | Built-in | Horn clause forward chaining inference and rule evaluation. |

---

## 8. Installation Commands
```bash
pip install sympy
```

---

## 9. Step-by-Step Algorithm
1. Declare propositions: Passed(Python), Passed(Math), Passed(DS), Credits>=60, Eligible(AI).
2. Define Knowledge Base Horn clauses: R1: Python & Math -> Eligible(AI); R2: Eligible(AI) & DS -> Eligible(DataScience).
3. Assert known facts for the target student into working memory.
4. Method 1 (Forward Chaining): Iteratively match antecedents; fire rules and add consequents until query is derived.
5. Method 2 (Resolution Refutation): Construct formula KB AND Not(Query).
6. Convert formula to Conjunctive Normal Form (CNF) using SymPy.
7. Test for satisfiability: If unsatisfiable (False), a contradiction is reached, proving the query is a theorem.
8. Present proof steps and formal conclusion.

---

## 10. Standalone Non-UI Python Program
File: `practical_11_logic.py`
Path: `practicals/practical_11_logic/non_ui.py`

### How to Run:
```bash
python practicals/practical_11_logic/non_ui.py
```

---

## 11. Advantages & Limitations

### Advantages:
- Mathematical soundness: Derived conclusions are guaranteed to be true if premises are true.
- Full explainability: Every step of the deduction chain can be examined.
- No training data required; operates directly on declared domain specifications.
- High reliability for critical legal, compliance, and academic eligibility applications.

### Limitations:
- Cannot handle fuzzy, uncertain, or probabilistic knowledge without probabilistic logic extensions.
- Manual knowledge engineering is time-consuming and difficult to scale to complex domains.
- First-Order Logic theorem proving is semi-decidable (can run forever if a query is false).

---

## 12. Model Viva Questions & Answers
### Q1: What is Modus Ponens?
**Answer:** A foundational inference rule stating that if premise P is true and implication P -> Q is true, then Q must be true.

### Q2: What is a Horn Clause?
**Answer:** A disjunction of literals containing at most one positive literal (e.g., ~A or ~B or C, equivalent to A & B -> C).

### Q3: How does Resolution Refutation work?
**Answer:** To prove query Q from knowledge base KB, negate Q (assert ~Q) and show that KB AND ~Q produces a contradiction (empty clause).

### Q4: What is Conjunctive Normal Form (CNF)?
**Answer:** A conjunction of one or more clauses, where each clause is a disjunction of literals (an AND of ORs).

### Q5: Why is forward chaining particularly efficient on Horn clauses?
**Answer:** Because inference can run in linear time O(n) relative to the size of the knowledge base, avoiding exponential search.

