"""Practical 1: simple reflex cleaning agent. Run with python Practical_01_Simple_Agent.py."""

def reflex_agent(percept):
    return "Suck" if percept == "Dirty" else "Move"


def main():
    room = ["Dirty", "Clean", "Dirty", "Clean", "Dirty"]
    print("Cleaning robot demo")
    print("Initial room:", room)
    for position, percept in enumerate(room):
        action = reflex_agent(percept)
        if action == "Suck":
            room[position] = "Clean"
        print(f"Tile {position}: saw {percept} -> {action}")
    print("Final room:", room)
    print("Goal (all clean) reached:", all(tile == "Clean" for tile in room))


if __name__ == "__main__":
    main()
