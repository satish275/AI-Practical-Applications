"""Practical 7: exact inference in a small Cloudy/Sprinkler/Rain Bayesian network."""
from itertools import product

P_C = 0.5
P_S = {True: 0.1, False: 0.5}
P_R = {True: 0.8, False: 0.2}
P_W = {(True, True): 0.99, (True, False): 0.90,
       (False, True): 0.90, (False, False): 0.01}


def joint(c, s, r, w):
    p = P_C if c else 1 - P_C
    ps = P_S[c] if s else 1 - P_S[c]
    pr = P_R[c] if r else 1 - P_R[c]
    pw = P_W[(s, r)] if w else 1 - P_W[(s, r)]
    return p * ps * pr * pw


def infer(evidence):
    total = numerator = 0.0
    for c, s, r, w in product((False, True), repeat=4):
        state = {"cloudy": c, "sprinkler": s, "rain": r, "wet_grass": w}
        if all(state[key] == value for key, value in evidence.items()):
            p = joint(c, s, r, w)
            total += p
            if c:
                numerator += p
    return numerator / total if total else 0.0


def main():
    p = infer({"wet_grass": True})
    print("Bayesian Network: Cloudy -> Sprinkler, Rain -> Wet Grass")
    print(f"P(Cloudy | WetGrass) = {p:.4f} ({p*100:.2f}%)")
    print("The network updates its belief about cloudy weather after observing wet grass.")


if __name__ == "__main__":
    main()
