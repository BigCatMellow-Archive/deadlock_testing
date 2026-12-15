"""Reproduce the event study from chart readings, with no network or third-party dependencies."""
import csv
from collections import Counter
from decimal import Decimal
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent
# Match ID, opponent, opponent deaths, Team Focus deaths, displayed Rift count.
GAMES = {
    "Q1": ("151298545", "GS", 45, 20, 3),
    "Q2": ("151310592", "GS", 47, 23, 3),
    "C": ("152306952", "OT", 40, 20, 3),
    "F1": ("152324662", "AUSKR", 30, 27, 5),
    "F2": ("152343093", "AUSKR", 37, 15, 3),
}


def read(name):
    with (ROOT / name).open(newline="", encoding="utf8") as stream:
        return list(csv.DictReader(stream))


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def seconds(clock):
    m, s = map(int, clock.split(":"))
    check(m >= 0 and 0 <= s < 60, clock)
    return m * 60 + s


def souls(value):
    if value.endswith("k"):
        return int(Decimal(value[:-1]) * 1000)
    return int(value)


def intervals(markers):
    for mark in markers.split():
        if "@" not in mark:
            yield seconds(mark), seconds(mark)
            continue
        count, span = mark.split("@")
        start, end = map(seconds, span.split("-"))
        check(start <= end and int(count) >= 2, mark)
        yield start, start
        for _ in range(int(count) - 2):
            yield start, end
        yield end, end


def quiet(spans, center, half_width):
    """Closed window. A grouped death straddling a boundary can remain unknown."""
    a, b = center - half_width, center + half_width
    if any(a <= lo <= hi <= b for lo, hi in spans):
        return "no"
    if any(lo <= b and hi >= a for lo, hi in spans):
        return "unknown"
    return "yes"


def study():
    deaths = {}
    for row in read("deaths.csv"):
        key = row["game"], row["side"]
        check(key not in deaths, key)
        deaths[key] = list(intervals(row["markers"]))
    check(len(deaths) == 2 * len(GAMES), "death rows")
    for game, (_, opponent, a, b, _) in GAMES.items():
        check(len(deaths[game, opponent]) == a and len(deaths[game, "TF"]) == b, game)
    rows = read("windows.csv")
    check(Counter(r["game"] for r in rows) == {k: v[4] for k,v in GAMES.items()}, "coverage")
    seen = set()
    for r in rows:
        game, clock, side = r["game"], r["clock"], r["side"]
        match, opponent = GAMES[game][:2]
        t = seconds(clock)
        check(r["match_id"] == match and r["opponent"] == opponent and side in ("TF", opponent), game)
        check((game,t) not in seen, "duplicate marker")
        seen.add((game,t))
        for col, offset in zip(["before60","before15","after15","after60"], [-60,-15,15,60]):
            check(abs(seconds(r[col])-t-offset) <= 3, (game, clock, col))
        sign = 1 if side == "TF" else -1
        a,b,c,d = [sign * souls(r["lead_"+col]) for col in ("b60","b15","a15","a60")]
        spans = deaths[game, opponent] + deaths[game, "TF"]
        yield (game, clock, side, b-a, c-b, d-c, d-a, d,
               *(quiet(spans, t, h) for h in (15,30,60)))


if __name__ == "__main__":
    data = list(study())
    print("game clock side pre near post full end quiet15 quiet30 quiet60")
    for row in data:
        print(*row)
    for col, label in enumerate(("pre","near","post","full","end"), start=3):
        values = [r[col] for r in data]
        print(label, "positive", sum(x > 0 for x in values), "median", median(values))
    for col, h in enumerate((15,30,60), start=8):
        print("no recorded death within", h, Counter(r[col] for r in data))
    print("near positive and post negative", sum(r[4] > 0 > r[5] for r in data))
    trailing = [r for r in data if r[7] - r[5] - r[4] < 0]
    print("behind before, ahead after, ahead at end among initially behind",
          len(trailing), sum(r[7]-r[5] > 0 for r in trailing), sum(r[7] > 0 for r in trailing))
    print("gave back the entire near gain by +60",
          [(r[0], r[1]) for r in data if r[4] > 0 and r[4]+r[5] <= 0])
    print("net change after -15 among the two death-free windows",
          [(r[0], r[1], r[4]+r[5]) for r in data if r[10] == "yes"])
    for game in GAMES:
        print("median excluding", game, median(r[4] for r in data if r[0] != game))
    for g, clock, *_ in data:
        nearby = [(r["side"], key, tm) for r in read("context.csv") if r["game"] == g
                  for key in ("guardians", "walkers", "rejuvenator_groups") for tm in r[key].split()
                  if abs(seconds(tm)-seconds(clock)) <= 60]
        print(g, clock, nearby)
