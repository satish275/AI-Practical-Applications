"""Practical 8: train a small Multinomial Naive Bayes spam classifier."""
from collections import Counter
import math
import re

MESSAGES = [
    "claim your free prize now", "limited offer click to win money",
    "urgent winner claim your cash prize", "free gift offer just for you",
    "team meeting is at ten tomorrow", "your class notes are attached",
    "can we reschedule our project meeting", "the order has been delivered",
    "please review the report before class", "your appointment is confirmed",
]
LABELS = ["spam"] * 4 + ["ham"] * 6


def words(text):
    return re.findall(r"[a-z]+", text.lower())


def train(messages, labels):
    class_docs = Counter(labels)
    word_counts = {label: Counter() for label in class_docs}
    token_totals = Counter()
    for message, label in zip(messages, labels):
        tokens = words(message)
        word_counts[label].update(tokens)
        token_totals[label] += len(tokens)
    vocab = {word for message in messages for word in words(message)}
    return class_docs, word_counts, token_totals, vocab


def predict(message, model):
    class_docs, word_counts, token_totals, vocab = model
    tokens = words(message)
    scores = {}
    for label, document_count in class_docs.items():
        score = math.log(document_count / sum(class_docs.values()))
        denominator = token_totals[label] + len(vocab)
        for token in tokens:
            score += math.log((word_counts[label][token] + 1) / denominator)
        scores[label] = score
    largest = max(scores.values())
    probabilities = {label: math.exp(value - largest) for label, value in scores.items()}
    total = sum(probabilities.values())
    probabilities = {label: value / total for label, value in probabilities.items()}
    label = max(probabilities, key=probabilities.get)
    return label, probabilities[label]


def main():
    model = train(MESSAGES, LABELS)
    print("Naive Bayes Spam Classifier")
    while True:
        try:
            message = input("Message (blank to quit): ").strip()
        except EOFError:
            break
        if not message:
            break
        label, confidence = predict(message, model)
        print(f"Prediction: {label.upper()} ({confidence:.1%} model confidence)")
    print("Demo complete. This small training set is for learning, not production filtering.")


if __name__ == "__main__":
    main()
