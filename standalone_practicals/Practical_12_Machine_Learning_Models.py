"""Practical 12: compare k-NN and a small decision tree on a toy flower dataset."""
from collections import Counter
from math import dist

# Two measurements per flower; labels are the three flower classes.
DATA = [
    ((1.0, .2), "setosa"), ((1.1, .1), "setosa"), ((1.2, .2), "setosa"),
    ((1.3, .3), "setosa"), ((1.4, .2), "setosa"), ((1.5, .4), "setosa"),
    ((1.6, .3), "setosa"), ((1.7, .4), "setosa"), ((1.8, .3), "setosa"),
    ((3.0, 1.0), "versicolor"), ((3.2, 1.1), "versicolor"), ((3.4, 1.2), "versicolor"),
    ((3.6, 1.3), "versicolor"), ((3.8, 1.2), "versicolor"), ((4.0, 1.4), "versicolor"),
    ((4.2, 1.5), "versicolor"), ((4.4, 1.4), "versicolor"), ((4.6, 1.6), "versicolor"),
    ((5.0, 1.8), "virginica"), ((5.2, 1.9), "virginica"), ((5.4, 2.0), "virginica"),
    ((5.6, 2.1), "virginica"), ((5.8, 2.0), "virginica"), ((6.0, 2.2), "virginica"),
    ((6.2, 2.3), "virginica"), ((6.4, 2.2), "virginica"), ((6.6, 2.4), "virginica"),
]


def knn_predict(train, point, k=3):
    nearest = sorted(train, key=lambda item: dist(item[0], point))[:k]
    return Counter(label for _, label in nearest).most_common(1)[0][0]


def gini(labels):
    counts = Counter(labels)
    total = len(labels)
    return 1 - sum((count / total) ** 2 for count in counts.values())


def build_tree(rows, depth=0, max_depth=3):
    labels = [label for _, label in rows]
    majority = Counter(labels).most_common(1)[0][0]
    if len(set(labels)) == 1 or depth >= max_depth:
        return ("leaf", majority)
    best = None
    for feature in range(2):
        values = sorted({point[feature] for point, _ in rows})
        for left, right in zip(values, values[1:]):
            threshold = (left + right) / 2
            low = [row for row in rows if row[0][feature] <= threshold]
            high = [row for row in rows if row[0][feature] > threshold]
            if not low or not high:
                continue
            impurity = (len(low) * gini([label for _, label in low]) +
                        len(high) * gini([label for _, label in high])) / len(rows)
            if best is None or impurity < best[0]:
                best = (impurity, feature, threshold, low, high)
    if best is None:
        return ("leaf", majority)
    _, feature, threshold, low, high = best
    return ("node", feature, threshold,
            build_tree(low, depth + 1, max_depth),
            build_tree(high, depth + 1, max_depth), majority)


def tree_predict(tree, point):
    if tree[0] == "leaf":
        return tree[1]
    _, feature, threshold, low, high, fallback = tree
    branch = low if point[feature] <= threshold else high
    return tree_predict(branch, point) if branch else fallback


def main():
    # A fixed 2/3 train, 1/3 test split makes the result reproducible.
    train = [row for i, row in enumerate(DATA) if i % 3 != 0]
    test = [row for i, row in enumerate(DATA) if i % 3 == 0]
    tree = build_tree(train)
    knn_correct = sum(knn_predict(train, point) == label for point, label in test)
    tree_correct = sum(tree_predict(tree, point) == label for point, label in test)
    print("Flower classifier comparison (toy measurements, 2/3 train / 1/3 test)")
    print(f"k-NN (k=3):     accuracy={knn_correct / len(test):.3f}")
    print(f"Decision tree:  accuracy={tree_correct / len(test):.3f}")
    point, actual = test[0]
    print("Example measurements:", point)
    print("Known class:", actual)
    print("k-NN prediction:", knn_predict(train, point))
    print("Decision tree prediction:", tree_predict(tree, point))


if __name__ == "__main__":
    main()
