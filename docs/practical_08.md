# Practical 08: Mini AI Application: NLP Classifier with Ethics & Explainability

## 1. Syllabus Objective
> Develop a mini AI application such as text classification, chatbot prototype or perception demo and report on ethics and explainability considerations.

---

## 2. Learning Outcomes
- Build an end-to-end NLP classification pipeline using TF-IDF and Multinomial Naive Bayes.
- Implement feature-level explainability to highlight influential keywords.
- Audit AI applications for algorithmic bias, data privacy, and human oversight.
- Implement automated PII sanitization for responsible AI deployment.

---

## 3. Simple Explanation
This practical creates an AI that reads customer support tickets and automatically categorizes them into Technical Support, Billing, Account Access, or General Inquiry. Crucially, the AI also explains its reasoning (showing which words made it choose that category) and runs an ethical check to protect privacy and flag uncertain predictions for human review.

---

## 4. Why Do We Need It?
Modern AI must be safe, explainable, and ethical. Deploying black-box models without privacy protections or fairness audits risks leaking sensitive user data and making biased, uninterpretable decisions.

---

## 5. Real-Life Example
Enterprise Telecom Customer Support Triage: When a user submits 'My internet is down and router is blinking red, please help user@college.edu', the system redacts the email, classifies the ticket as 'Technical Support' with 94% confidence, highlights 'internet' and 'router' as key terms, and routes it directly to network technicians.

---

## 6. Where Do We Use It?
- Automated Customer Support Ticket Routing (Zendesk, Freshdesk)
- Financial Transaction Fraud Alert Triage
- Content Moderation on Social Media Platforms
- Legal & Medical Document Classification

---

## 7. Python Libraries
| Library | Type | Purpose |
|---|---|---|
| `scikit-learn (TfidfVectorizer, MultinomialNB)` | External | Text tokenization, TF-IDF vectorization, and multi-class classification. |
| `re` | Built-in | Regular expressions for Personally Identifiable Information (PII) detection and redaction. |

---

## 8. Installation Commands
```bash
pip install scikit-learn
```

---

## 9. Step-by-Step Algorithm
1. Assemble a balanced training corpus of customer inquiries across 4 categories.
2. Implement PII sanitization filter using regex to redact emails, phone numbers, and credit cards.
3. Transform sanitized training text into numerical feature matrices using TF-IDF vectorizer.
4. Train Multinomial Naive Bayes classifier on TF-IDF vectors.
5. Process incoming query: sanitize PII, transform vector, predict category and class probabilities.
6. Compute Explainability weights: extract highest TF-IDF feature weights for input words.
7. Conduct Ethics Audit: check confidence against 70% threshold; if low, flag for human agent escalation.
8. Return formatted output with classification, confidence, explainability, and ethics report.

---

## 10. Standalone Non-UI Python Program
File: `practical_08_mini_ai.py`
Path: `practicals/practical_08_mini_ai/non_ui.py`

### How to Run:
```bash
python practicals/practical_08_mini_ai/non_ui.py
```

---

## 11. Advantages & Limitations

### Advantages:
- High throughput: Can triage thousands of support tickets per second.
- Built-in explainability: Users see exactly which words influenced the decision.
- Privacy-first: PII is redacted before passing to the model.
- Human-in-the-loop: Automatically escalates low-confidence cases to human agents.

### Limitations:
- Bag-of-words / TF-IDF models ignore word order and complex grammar.
- Vulnerable to domain shift if customers use slang or vocabulary absent from training data.
- Does not understand multi-intent queries without complex multi-label extensions.

---

## 12. Model Viva Questions & Answers
### Q1: What does TF-IDF stand for and what does it measure?
**Answer:** Term Frequency-Inverse Document Frequency; it reflects how important a word is to a document relative to an entire corpus.

### Q2: Why is explainability critical in modern AI applications?
**Answer:** To ensure decisions are fair, auditable, debuggable, and compliant with regulations like the EU AI Act and GDPR.

### Q3: What is the role of a 'Human-in-the-Loop' protocol?
**Answer:** It ensures that when an automated AI model has low confidence, critical decisions are escalated to human experts rather than guessed automatically.

### Q4: How does PII redaction protect data privacy?
**Answer:** It removes sensitive personal attributes (credit cards, phone numbers, emails) before text is stored or processed by external models.

### Q5: Why is Multinomial Naive Bayes well-suited for text classification?
**Answer:** Because it handles discrete word count/frequency distributions effectively and trains quickly even with large vocabularies.

