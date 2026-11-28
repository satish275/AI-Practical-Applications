"""Practical 10: value iteration and policy extraction for a small grid-world MDP."""
ROWS, COLS = 4, 4
WALLS = {(1, 1)}
TERMINALS = {(0, 3): 1.0, (3, 3): -1.0}
ACTIONS = {"^": (-1, 0), "v": (1, 0), "<": (0, -1), ">": (0, 1)}
GAMMA, STEP_REWARD, THETA = 0.9, -0.04, 1e-8


def transition(state, move):
    r, c = state
    dr, dc = ACTIONS[move]
    nxt = (r + dr, c + dc)
    if not (0 <= nxt[0] < ROWS and 0 <= nxt[1] < COLS) or nxt in WALLS:
        return state
    return nxt


def value_iteration():
    states = [(r, c) for r in range(ROWS) for c in range(COLS) if (r, c) not in WALLS]
    values = {s: 0.0 for s in states}
    while True:
        delta = 0.0
        updated = values.copy()
        for state in states:
            if state in TERMINALS:
                updated[state] = TERMINALS[state]
                continue
            updated[state] = STEP_REWARD + GAMMA * max(
                values[transition(state, action)] for action in ACTIONS
            )
            delta = max(delta, abs(updated[state] - values[state]))
        values = updated
        if delta < THETA:
            break
    return values


def main():
    values = value_iteration()
    print("Value iteration (wall=##, terminal values shown):")
    for r in range(ROWS):
        row = []
        for c in range(COLS):
            s = (r, c)
            row.append("  ##  " if s in WALLS else f"{values[s]:6.2f}")
        print(" ".join(row))
    print("Policy:")
    for r in range(ROWS):
        row = []
        for c in range(COLS):
            s = (r, c)
            if s in WALLS:
                row.append(" # ")
            elif s in TERMINALS:
                row.append(" + " if TERMINALS[s] > 0 else " - ")
            else:
                best = max(ACTIONS, key=lambda a: values[transition(s, a)])
                row.append(f" {best} ")
        print("".join(row))


if __name__ == "__main__":
    main()
