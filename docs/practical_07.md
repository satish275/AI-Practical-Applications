# Practical 07: Bayesian Network and Probabilistic Inference

## 1. Syllabus Objective
> Model a simple Bayesian network or probabilistic classifier for prediction or diagnosis and perform inference using a suitable Python library.

---

## 2. Learning Outcomes
- Construct Directed Acyclic Graphs (DAGs) representing conditional dependencies.
- Compute joint probabilities via the chain rule of Bayesian networks.
- Perform exact probabilistic inference using enumeration and Bayes' Rule.
- Train and evaluate a Scikit-Learn Bernoulli Naive Bayes probabilistic classifier.

---

## 3. Simple Explanation
Real-world AI cannot always be 100% certain. Bayesian Networks use probability to reason under uncertainty. If you observe that the grass outside is wet, was it caused by rain or by a lawn sprinkler? Bayes' theorem calculates the exact probability of rain given the wet grass evidence, combining prior likelihoods with conditional observations.

---

## 4. Why Do We Need It?
Strict logic (True/False) fails when sensors are noisy or information is incomplete. Probabilistic reasoning lets AI make sound decisions despite uncertainty.

---

## 5. Real-Life Example
Outdoor Marathon & Flight Dispatch Advisory: Flight dispatchers monitor weather variables: Rain, Wet Runways, and Visibility. Observing wet runways updates the probability of severe weather from 20% to 35.8%, triggering automatic travel warnings and event contingency preparations.

---

## 6. Where Do We Use It?
- Medical Diagnosis Decision Support Systems
- Spam Email Filtering (Bayesian Filters)
- Weather Forecasting & Flight Safety Advisories
- Credit Card Fraud Detection under Incomplete Information

---

## 7. Python Libraries
| Library | Type | Purpose |
|---|---|---|
| `scikit-learn (BernoulliNB)` | External | Probabilistic Naive Bayes classification with predict_proba outputs. |
| `numpy` | External | Matrix representations for feature inputs and probability distributions. |

---

## 8. Installation Commands
```bash
pip install scikit-learn numpy
```

---

## 9. Step-by-Step Algorithm
1. Define random variables: Rain (R), Sprinkler (S), Wet Grass (W), Slippery Road (SR), Cancel Event (C).
2. Establish directed dependencies: R -> S, (R, S) -> W, R -> SR, (R, W) -> C.
3. Define prior probabilities P(R) and Conditional Probability Tables (CPTs).
4. Compute joint probability: P(R, S, W, SR, C) = P(R) * P(S|R) * P(W|S,R) * P(SR|R) * P(C|R,W).
5. Apply user-asserted evidence (e.g., W = True).
6. Sum over unobserved hidden variables (Marginalization) to compute P(Evidence).
7. Normalize to find posterior distribution P(Query | Evidence).
8. Benchmark with Scikit-Learn BernoulliNB classifier on synthetic scenario dataset.

---

## 10. Standalone Non-UI Python Program
File: `practical_07_bayesian.py`
Path: `practicals/practical_07_bayesian/non_ui.py`

### How to Run:
```bash
python practicals/practical_07_bayesian/non_ui.py
```

---

## 11. Advantages & Limitations

### Advantages:
- Principled mathematical handling of real-world noise and uncertainty.
- Compact representation: Factoring reduces joint distribution storage from exponential to linear.
- Bidirectional inference: Can reason diagnostic (effects to causes) and causal (causes to effects).
- Outputs calibrated probability percentages rather than black-box binary decisions.

### Limitations:
- Exact inference in general Bayesian networks is NP-hard for large, densely connected graphs.
- Requires accurate conditional probability tables, which can be difficult to elicit from experts.
- Standard networks assume discrete states; continuous variables require discretization or Gaussian approximations.

---

## 12. Model Viva Questions & Answers
### Q1: State Bayes' Theorem and define each term.
**Answer:** P(A|B) = [P(B|A) * P(A)] / P(B), where P(A|B) is posterior, P(B|A) is likelihood, P(A) is prior, and P(B) is marginal evidence.

### Q2: What is a Conditional Probability Table (CPT)?
**Answer:** A table specifying the probability distribution of a node given each combination of values of its parent nodes in a Bayesian network.

### Q3: What is the 'explaining away' phenomenon in Bayesian networks?
**Answer:** When two competing causes can explain an effect, confirming one cause reduces the probability of the other cause.

### Q4: Why is the Naive Bayes assumption called 'naive'?
**Answer:** Because it makes the strong, often unrealistic assumption that all features are conditionally independent given the class label.

### Q5: How does marginalization work during inference by enumeration?
**Answer:** By summing the joint probabilities over all possible values of the hidden, unobserved variables to isolate the query variable.

