"""Offline audit of displayed Rejuvenator clocks and a separate illustrative timing game."""
from collections import Counter
import csv
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(path):
    with (ROOT / path).open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def seconds(clock):
    m, s = map(int, clock.split(":"))
    if m < 0 or not 0 <= s < 60:
        raise ValueError(clock)
    return 60 * m + s


def measure(row):
    groups = [[seconds(t) for t in row[key].split()] for key in ("upper_times", "lower_times")]
    times = sorted(groups[0] + groups[1])
    if len(times) != 3 or any(sorted(g) != g for g in groups):
        raise ValueError(row)
    a, b, c = times
    if not all(groups):
        result = "sweep"
    elif groups[0][0] == groups[1][0]:
        result = "split_tie"
    else:
        first = min(groups, key=lambda g: g[0])
        result = "split_first_majority" if len(first) == 2 else "split_first_minority"
    return a, b-a, c-a, result


def episodes():
    games = read("games.csv")
    lookup = {g["match_id"]: g for g in games}
    if len(lookup) != len(games) or any(g["status"] not in ("chart", "missing") for g in games):
        raise ValueError("game manifest")
    seen = {}
    for row in read("claims.csv"):
        key = row["match_id"]
        g = lookup[key]
        start, second, last, outcome = measure(row)
        if g["status"] != "chart" or start <= seen.get(key, -1):
            raise ValueError(row)
        seen[key] = start + last
        yield g["event"], key, start, second, last, outcome


def gap_bounds(sample, delay=2):
    """Classify elapsed time under one common clock with half-open one-second bins."""
    if not isinstance(delay, int) or delay < 1:
        raise ValueError("positive integer delay required")
    return tuple(tuple(sum(predicate(r[col]) for r in sample) for predicate in (
        lambda gap: gap < delay, lambda gap: gap == delay, lambda gap: gap > delay
    )) for col in (3, 4))


def report(sample):
    return dict(episodes=len(sample), claims=3*len(sample),
                second=sorted(Counter(r[3] for r in sample).items()),
                last=sorted(Counter(r[4] for r in sample).items()),
                outcome=dict(Counter(r[5] for r in sample)),
                at_least_two=[sum(r[i] >= 2 for r in sample) for i in (3, 4)],
                bounds=gap_bounds(sample))


def value(prior, accuracy):
    """Best immediate and contingent payoffs. Four units for a correct binary choice."""
    if not (0 <= prior <= 1 and 0 <= accuracy <= 1):
        raise ValueError("probability out of range")
    p, a = F(prior), F(accuracy)
    now = 4 * max(p, 1-p)
    after = 4 * (max(p*a, (1-p)*(1-a)) + max(p*(1-a), (1-p)*a))
    return now, after


def timing():
    """Rows are assign now and reserve. Columns are measured opponent and rush."""
    now, after = value(F(1, 2), F(4, 5))
    # Invented rush effects. Early assignment punishes it, delay often expires.
    return ((now, F(3)), (after, after/4))


def mix(matrix):
    """Indifference probabilities for an interior zero-sum two-by-two game."""
    (a,b), (c,d) = matrix
    gap = a-b-c+d
    if gap == 0:
        raise ValueError("no unique interior solution")
    early, rush = (d-c)/gap, (a-c)/gap
    if not (0 < early < 1 and 0 < rush < 1):
        raise ValueError("not an interior solution")
    return early, rush, early*a+(1-early)*c


if __name__ == "__main__":
    data = list(episodes())
    for event in ["6", "5", "both"]:
        print(event, report([r for r in data if event in ("both", r[0])]))
    print("Missing charts", [g["match_id"] for g in read("games.csv") if g["status"]=="missing"])
    print("Illustration only. Early, rush, value", *mix(timing()))
