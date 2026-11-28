"""Practical 6: solve the Australia map-coloring CSP by backtracking."""
NEIGHBORS = {
    "WA": {"NT", "SA"}, "NT": {"WA", "SA", "QLD"},
    "SA": {"WA", "NT", "QLD", "NSW", "V"},
    "QLD": {"NT", "SA", "NSW"}, "NSW": {"QLD", "SA", "V"},
    "V": {"SA", "NSW"}, "T": set(),
}
COLORS = ("Red", "Green", "Blue")


def solve(assignment):
    if len(assignment) == len(NEIGHBORS):
        return assignment
    region = max((r for r in NEIGHBORS if r not in assignment),
                 key=lambda r: sum(n in assignment for n in NEIGHBORS[r]))
    for color in COLORS:
        if all(assignment.get(n) != color for n in NEIGHBORS[region]):
            assignment[region] = color
            result = solve(assignment)
            if result is not None:
                return result
            del assignment[region]
    return None


def main():
    solution = solve({})
    print("Australia map-coloring solution:")
    for region, color in solution.items():
        print(f"  {region}: {color}")
    valid = all(solution[r] != solution[n] for r, ns in NEIGHBORS.items() for n in ns)
    print("Constraint check:", "PASS" if valid else "FAIL")


if __name__ == "__main__":
    main()
