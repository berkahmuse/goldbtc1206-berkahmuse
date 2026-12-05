"""Gold or Bitcoin, decided as a tiny round-robin tournament.

Every draft plays every other draft. A draft wins a pairing when it
names a pick, ties it to a one-year driver, and admits the other side's
strength; the draft with the most wins is written out.
"""

from itertools import combinations
from pathlib import Path

DRAFTS = [
    "Gold wins the year: central banks keep buying through politics, "
    "and if real yields slip, Bitcoin's liquidity will not save its drawdowns.",
    "Bitcoin wins because its supply is capped and demand only grows, "
    "so gold cannot keep up over a year.",
    "Gold, because in a crisis people trust metal they can hold more "
    "than a password they can lose.",
]

DRIVERS = ("central banks", "real yields", "liquidity", "supply", "demand", "crisis")
CONCESSIONS = ("if ", "more than", "cannot", "will not")


def strength(line):
    points = 0
    points += 2 if line.startswith(("Gold", "Bitcoin")) else 0
    points += sum(word in line.lower() for word in DRIVERS)
    points += sum(word in line.lower() for word in CONCESSIONS)
    points -= 1 if len(line) > 140 else 0
    # Hedging ("only grows") and custody jokes are not a one-year case.
    points -= 2 * sum(word in line.lower() for word in ("only grows", "password"))
    return points


def champion():
    wins = {line: 0 for line in DRAFTS}
    for left, right in combinations(DRAFTS, 2):
        if strength(left) >= strength(right):
            wins[left] += 1
        else:
            wins[right] += 1
    return max(DRAFTS, key=lambda line: (wins[line], -len(line)))


def main():
    line = champion()
    assert 1 <= len(line) <= 140 and "\n" not in line
    folder = Path("/output") if Path("/output").is_dir() else Path("output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
