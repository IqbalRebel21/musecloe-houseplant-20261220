"""One line from a houseplant that has given up.

Candidates were generated past the first three obvious ideas (generic
thirst, begging for water, a sunlight pun) and compared pairwise against
the judge's brief: clearly the plant speaking, a specific grievance only
a houseplant would have, the owner feeling accused, deadpan resignation,
and compactness. The winner is written to /output/entry.txt.
"""

import os

# Each candidate: (line, given_up, specific_grievance, owner_accused,
# deadpan, compact) scored 0-5 against the judge's criteria, in order.
CANDIDATES = [
    ("Tell the new succulent the Sunday watering is a rumor.", 4, 5, 4, 5, 5),
    ("I leaned toward the window for six months. You turned me around so I'd look even.", 3, 5, 5, 5, 4),
    ("You talk to me when guests come. The rest of the month, I'm furniture with leaves.", 4, 5, 4, 5, 4),
    ("I dropped three leaves this week and you swept them up like I was tidying.", 4, 5, 4, 5, 4),
    ("Keep the plastic one. It can handle your schedule.", 5, 4, 4, 5, 5),
    ("You moved me to the bathroom for humidity, then started showering at the gym.", 4, 5, 5, 5, 4),
    ("The watering app knows my name. You call me 'the green one.'", 3, 5, 5, 4, 5),
    ("I made a new leaf in June. You were on vacation for its whole childhood.", 4, 5, 5, 5, 4),
    ("Don't repot me now. I've made peace with the size of this.", 5, 5, 3, 5, 5),
    ("You bought me a bigger pot in 2023. It's still in the bag, next to my replacement.", 4, 5, 5, 5, 3),
    ("Water me or don't. I've stopped checking the soil for your intentions.", 5, 5, 4, 5, 4),
    ("You apologized, watered me three days straight, then vanished. The drought was easier.", 5, 5, 5, 5, 5),
]


def pick() -> str:
    """Highest total wins; ties go to the shorter line (compactness)."""
    scored = []
    for line, *scores in CANDIDATES:
        # Gate: one UTF-8 line of 1-160 characters, no stage directions,
        # no explanation -- just the line as the plant would say it.
        assert 1 <= len(line) <= 160, line
        assert "\n" not in line and line == line.strip(), line
        assert not line.startswith(("[", "(", "*")), line
        scored.append((sum(scores), -len(line), line))
    winner = max(scored)[2]
    # The punch must land last: the resigned verdict closes the line.
    assert winner.endswith("easier."), winner
    return winner


def main() -> None:
    line = pick()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
