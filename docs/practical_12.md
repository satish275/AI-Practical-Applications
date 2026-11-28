# Practical 12: Supervised AI Learning Models Comparison

## 1. Syllabus Objective
> Implement a simple AI learning model such as k-NN, decision tree, Naive Bayes, or perceptron and compare results on a toy dataset.

---

## 2. Learning Outcomes
- Implement and train 4 distinct supervised machine learning paradigms.
- Evaluate models using Accuracy, Precision, Recall, F1-Score, and Confusion Matrices.
- Understand the impact of feature scaling on distance-based vs tree-based models.
- Perform interactive multi-model predictions on sample student profiles.

---

## 3. Simple Explanation
Machine learning enables computers to learn patterns directly from data rather than following hand-written rules. In this practical, we train four classic AI models on student academic data (study hours, attendance, assignments, previous exam score) to predict whether a student will achieve Distinction, Pass, or is At-Risk, comparing which algorithm performs best.

---

## 4. Why Do We Need It?
Writing manual rules for complex data with many variables is impossible. Machine learning models automatically learn decision boundaries from historic examples to make accurate predictions on new data.

---

## 5. Real-Life Example
University Student Success Early Warning System: Academic advisors monitor students throughout the semester. By feeding weekly study hours, lecture attendance, and assignment completion into the models, the system identifies at-risk students in week 4, enabling proactive tutoring before final exams.

---

## 6. Where Do We Use It?
- Academic Early Warning & Student Retention Systems
- Credit Risk Scoring & Loan Default Prediction
- E-Commerce Customer Churn Prediction
- Medical Diagnosis Risk Stratification

---

## 7. Python Libraries
| Library | Type | Purpose |
|---|---|---|
| `scikit-learn` | External | Model implementations (KNeighborsClassifier, DecisionTreeClassifier, GaussianNB, Perceptron) and evaluation metrics. |
| `pandas` | External | Dataset creation and tabular feature manipulation. |
| `numpy` | External | Array transformations and synthetic feature generation. |

---

## 8. Installation Commands
```bash
pip install scikit-learn pandas numpy
```

---

## 9. Step-by-Step Algorithm
1. Generate reproducible dataset of 150 student profiles with 4 continuous features and 3 classes.
2. Split dataset into 75% Training set and 25% Testing set using stratified sampling.
3. Apply StandardScaler to normalize features for distance-sensitive models (k-NN, Perceptron).
4. Train k-Nearest Neighbors (k=5) using Euclidean distance.
5. Train Decision Tree (max_depth=4) using Gini Impurity splits.
6. Train Gaussian Naive Bayes using conditional Gaussian feature distributions.
7. Train Perceptron linear classifier using stochastic gradient descent.
8. Compute test performance metrics: Accuracy, Precision, Recall, F1-Score, and Confusion Matrix.
9. Display comparison table and execute live predictions on user-submitted student profiles.

---

## 10. Standalone Non-UI Python Program
File: `practical_12_learning.py`
Path: `practicals/practical_12_learning/non_ui.py`

### How to Run:
```bash
python practicals/practical_12_learning/non_ui.py
```

---

## 11. Advantages & Limitations

### Advantages:
- Comprehensive benchmark: Evaluates 4 foundational machine learning paradigms on identical data.
- Decision Trees provide intuitive, human-readable rule branches.
- Naive Bayes requires minimal training time and handles high dimensionality well.
- k-NN naturally adapts to complex nonlinear multi-modal decision boundaries.

### Limitations:
- k-NN is computationally expensive at inference time (lazy learner) and sensitive to irrelevant features.
- Perceptron can only separate linearly separable classes (fails on XOR problems).
- Decision Trees are prone to overfitting without depth pruning.
- Naive Bayes assumes feature independence, which rarely holds perfectly in real-world data.

---

## 12. Model Viva Questions & Answers
### Q1: What is the difference between supervised and unsupervised learning?
**Answer:** Supervised learning trains on labeled input-output pairs (features + ground truth target); unsupervised learning finds patterns in unlabeled data.

### Q2: Why is feature scaling essential for k-NN but not for Decision Trees?
**Answer:** k-NN computes Euclidean distances, where features with larger scales dominate; Decision Trees make scale-invariant single-feature threshold splits.

### Q3: What is the difference between Precision and Recall?
**Answer:** Precision is the ratio of true positives to total predicted positives (exactness); Recall is the ratio of true positives to actual positives (completeness).

### Q4: Why can a standard Perceptron not solve the XOR problem?
**Answer:** Because a single perceptron can only learn linearly separable decision boundaries, and XOR requires a nonlinear boundary.

### Q5: What does Gini Impurity measure in a Decision Tree?
**Answer:** The probability that a randomly chosen element from the set would be incorrectly labeled if it were randomly labeled according to the class distribution in the subset.

