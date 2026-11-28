# Practical 05: Rule-Based Expert System and Diagnostic Advisory

## 1. Syllabus Objective
> Build a small rule-based expert system or logic inference engine for a diagnosis or advisory problem.

---

## 2. Learning Outcomes
- Understand the components of an Expert System: Working Memory, Rule Base, and Inference Engine.
- Implement Forward Chaining (data-driven reasoning from facts to conclusions).
- Format domain knowledge into declarative IF-THEN production rules.
- Generate actionable recommendations and certainty factors for diagnostic reports.

---

## 3. Simple Explanation
An expert system mimics the decision-making ability of a human specialist. It stores facts known about a problem (like 'computer won't boot' and 'beeping sounds') and checks a knowledge base of expert IF-THEN rules. When the conditions of a rule match the observed facts, the rule fires and produces an expert diagnosis with step-by-step repair instructions.

---

## 4. Why Do We Need It?
Human experts are expensive, scarce, and prone to fatigue. An expert system captures specialized institutional knowledge so technicians and help desks can diagnose problems quickly and consistently.

---

## 5. Real-Life Example
IT Help Desk & Network Operations Center (NOC): When an employee's computer cannot access the intranet, the automated troubleshooter asks three questions: Can you ping the IP? Does the browser show DNS error? Are you on Wi-Fi? Matching these facts fires Rule #5: 'DNS Resolver Failure', instructing the user to flush DNS cache without waiting for an IT technician.

---

## 6. Where Do We Use It?
- Computer Hardware & Network Fault Diagnostics
- Industrial Machine Predictive Maintenance Advisories
- Banking Credit & Loan Eligibility Screening
- Automotive Engine Fault Code Scanners (OBD-II)

---

## 7. Python Libraries
| Library | Type | Purpose |
|---|---|---|
| `Standard Python` | Built-in | Declarative dictionaries, sets, and forward chaining rule evaluation. |

---

## 8. Installation Commands
```bash
# Standard Python built-in, no external libraries required
python --version
```

---

## 9. Step-by-Step Algorithm
1. Define the Working Memory containing user-asserted observational facts (symptoms).
2. Define the Rule Base consisting of production rules: IF (Antecedents) THEN (Consequent / Diagnosis).
3. Initialize Fired Rules registry to avoid redundant firings.
4. Match Phase: Iterate over each rule and check if all antecedents exist in Working Memory.
5. Conflict Resolution: Select matching rules based on specificity and priority.
6. Execution Phase: Fire matching rules, derive diagnostic conclusions, and assert recommended corrective actions.
7. Compile comprehensive report displaying matched symptoms, triggered rules, and step-by-step remedies.

---

## 10. Standalone Non-UI Python Program
File: `practical_05_expert_system.py`
Path: `practicals/practical_05_expert_system/non_ui.py`

### How to Run:
```bash
python practicals/practical_05_expert_system/non_ui.py
```

---

## 11. Advantages & Limitations

### Advantages:
- High transparency: Every decision can be explained by showing which rules fired and why.
- Separation of domain knowledge (rules) from execution engine (inference algorithm).
- Easy to maintain: Adding new expert knowledge requires adding new rules without changing code.
- Delivers consistent expert recommendations 24/7.

### Limitations:
- Cannot learn automatically from raw data; relies entirely on manual rule formulation.
- Rule conflicts and combinatorial explosion occur when rule bases exceed hundreds of rules.
- Brittle when faced with novel situations outside the pre-programmed knowledge base.

---

## 12. Model Viva Questions & Answers
### Q1: What are the three core components of an Expert System?
**Answer:** 1. Knowledge Base (rules and facts), 2. Working Memory (active state/inputs), 3. Inference Engine (reasoning mechanism).

### Q2: What is Forward Chaining?
**Answer:** A data-driven reasoning strategy that starts with known facts and applies rules to deduce new facts or final conclusions.

### Q3: How does Backward Chaining differ from Forward Chaining?
**Answer:** Backward chaining is goal-driven; it starts with a hypothesis and works backward to find supporting facts in memory.

### Q4: What is conflict resolution in rule-based systems?
**Answer:** The strategy used by the inference engine to decide which rule to fire when multiple rules have their conditions satisfied simultaneously.

### Q5: Why are expert systems considered 'explainable AI'?
**Answer:** Because the system can provide a clear audit trail of exactly which rules fired and which facts satisfied their conditions.

