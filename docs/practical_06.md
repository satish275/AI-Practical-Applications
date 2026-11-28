# Practical 06: Constraint Satisfaction Problems (CSP)

## 1. Syllabus Objective
> Solve a constraint satisfaction problem such as map coloring, Sudoku or N-Queens using backtracking and consistency checking.

---

## 2. Learning Outcomes
- Formulate problems formally as Variables (X), Domains (D), and Constraints (C).
- Implement Backtracking Search for constraint satisfaction.
- Apply the Minimum Remaining Values (MRV) heuristic to guide variable selection.
- Implement Forward Checking and consistency checks to prune invalid branches early.

---

## 3. Simple Explanation
A Constraint Satisfaction Problem (CSP) involves finding values for a group of variables subject to specific rules or restrictions. In map coloring, each territory is a variable, the colors (Red, Green, Blue) are the domain, and the constraint is that neighboring territories cannot have the same color. Backtracking systematically tries colors, backing up whenever a conflict occurs.

---

## 4. Why Do We Need It?
Standard brute-force trial has an astronomical search space ($3^7 = 2,187$ for 7 regions, $9^{81}$ for Sudoku). CSP heuristics prune impossible color combinations immediately, solving problems in a few steps.

---

## 5. Real-Life Example
College Exam Timetable & Classroom Scheduling: Variables are courses, domains are timeslots and classrooms, and constraints are: no student can have two exams at the same time, and no room can host two exams simultaneously. CSP solvers generate conflict-free university schedules in seconds.

---

## 6. Where Do We Use It?
- University Course & Exam Timetable Scheduling
- Airline Crew & Flight Scheduling
- Radio Frequency & Mobile Cell Tower Channel Assignment
- Sudoku, Crossword, and Logic Puzzle Solvers

---

## 7. Python Libraries
| Library | Type | Purpose |
|---|---|---|
| `Standard Python` | Built-in | Recursive backtracking, domain dictionaries, and adjacency validation. |

---

## 8. Installation Commands
```bash
# Standard Python built-in, no external dependencies
python --version
```

---

## 9. Step-by-Step Algorithm
1. Define Variables: Regions {WA, NT, SA, Q, NSW, V, T}.
2. Define Domains: Colors {Red, Green, Blue}.
3. Define Constraints: For all adjacent regions (u, v), Color(u) != Color(v).
4. Select unassigned variable using MRV (Minimum Remaining Values heuristic).
5. Iterate through values in domain; check consistency with current assignments.
6. If consistent, assign color and apply Forward Checking to reduce neighbor domains.
7. Recurse to next unassigned variable.
8. If dead end (domain wipeout), backtrack: undo assignment and restore neighbor domains.
9. Terminate when all variables are successfully assigned.

---

## 10. Standalone Non-UI Python Program
File: `practical_06_csp.py`
Path: `practicals/practical_06_csp/non_ui.py`

### How to Run:
```bash
python practicals/practical_06_csp/non_ui.py
```

---

## 11. Advantages & Limitations

### Advantages:
- Standardized formulation: Once modeled as a CSP, generic solvers can solve the problem.
- Domain reduction and consistency checking drastically reduce the search tree.
- MRV heuristic dramatically cuts down backtracking steps.
- Guarantees that any returned solution satisfies all specified constraints.

### Limitations:
- Worst-case time complexity is NP-complete (exponential in number of variables).
- Defining complex non-binary or global constraints can be challenging.
- Can still require extensive backtracking if constraints are overly tight or unsatisfiable.

---

## 12. Model Viva Questions & Answers
### Q1: What are the three components of a Constraint Satisfaction Problem?
**Answer:** Variables (X), Domains (D), and Constraints (C).

### Q2: What is the Minimum Remaining Values (MRV) heuristic?
**Answer:** It chooses the unassigned variable that has the fewest legal values remaining in its domain (also called the 'most constrained variable' heuristic).

### Q3: What is Forward Checking in CSP?
**Answer:** Whenever a variable is assigned a value, Forward Checking removes conflicting values from the domains of all unassigned neighboring variables.

### Q4: What is Arc Consistency (AC-3)?
**Answer:** A condition where for every value in variable Xi's domain, there exists at least one legal value in neighboring variable Xj's domain satisfying the binary constraint.

### Q5: Why is Map Coloring an NP-complete problem?
**Answer:** Determining whether a planar graph can be colored with 3 colors (3-Colorability) is a classic NP-complete problem.

