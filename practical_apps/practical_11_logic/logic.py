"""Practical 11: forward-chain propositional Horn rules to infer new facts."""

RULES = [
    ({"has_feathers"}, "bird"),
    ({"bird", "cannot_fly"}, "penguin"),
    ({"bird", "can_fly"}, "flying_bird"),
    ({"penguin"}, "cannot_fly"),
]


def forward_chain(facts):
    facts = set(facts)
    changed = True
    while changed:
        changed = False
        for premises, conclusion in RULES:
            if premises <= facts and conclusion not in facts:
                facts.add(conclusion)
                print(f"Inferred {conclusion} from {', '.join(sorted(premises))}")
                changed = True
    return facts


def main():
    print("Propositional logic inference demo")
    print("Initial facts: has_feathers, cannot_fly")
    facts = forward_chain({"has_feathers", "cannot_fly"})
    print("Final facts:", ", ".join(sorted(facts)))
    print("Query: is it a penguin?", "YES" if "penguin" in facts else "NO")


if __name__ == "__main__":
    main()
