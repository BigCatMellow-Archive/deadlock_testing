"""Recompute Team Focus phase and objective comparisons from the archived studies."""
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from rifts.analyze import GAMES, check, intervals, read, seconds, study


def count(spans, start, stop):
    """Half-open window. Reject imprecise markers that could change the answer."""
    certain = sum(start <= first and last < stop for first, last in spans)
    possible = sum(first < stop and last >= start for first, last in spans)
    check(certain == possible, ("ambiguous death", start, stop, certain, possible))
    return certain


def episodes(rows, team_column):
    times = []
    for row in rows:
        upper, lower = (list(map(seconds, row[c].split()))
                        for c in ("upper_times", "lower_times"))
        check(len(upper + lower) == 3, "incomplete crystal episode")
        check(team_column in ("upper", "lower"), "unknown team row")
        times.append((min(upper + lower), max(upper + lower),
                      len(upper if team_column == "upper" else lower)))
    times.sort()
    check(times and all(x[1] < y[0] for x, y in zip(times, times[1:])),
          "missing or overlapping episodes")
    return tuple(n for _, _, n in times)


def matches(split=15):
    rifts = defaultdict(list)
    for game, clock, side, *_ in study():
        rifts[game].append((seconds(clock), side))
    deaths = {(r["game"], r["side"]): list(intervals(r["markers"]))
              for r in read("deaths.csv")}
    event = [r for r in read("../options/games.csv") if r["event"] == "6"]
    by_id = {r["match_id"]: r for r in event}
    check(len(event) == len(by_id) and set(by_id) == {v[0] for v in GAMES.values()},
          "manifest mismatch")
    claims = defaultdict(list)
    for row in read("../options/claims.csv"):
        claims[row["match_id"]].append(row)
    for game, (match, enemy, *_) in GAMES.items():
        row = by_id[match]
        check({row["lower"], row["upper"]} == {enemy, "TF"}, match)
        column = "upper" if row["upper"] == "TF" else "lower"
        shares = episodes(claims[match], column)
        sides = tuple(s for _, s in sorted(rifts[game]))
        phases = [tuple(count(deaths[game, side], minute * 60, (minute + 10) * 60)
                        for side in (enemy, "TF")) for minute in (split - 10, split)]
        yield game, phases, sides, shares


def totals(data):
    data = list(data)
    check(bool(data), "empty sample")
    pairs = [tuple(sum(p[i][j] for _, p, _, _ in data) for j in (0, 1)) for i in (0, 1)]
    all_drops = [n for _, _, _, ns in data for n in ns]
    last = [ns[-1] for _, _, _, ns in data]
    earlier = [n for _, _, _, ns in data for n in ns[:-1]]
    return dict(phases=pairs,
                fewer_deaths=sum(p[1][1] < p[0][1] for _, p, _, _ in data),
                more_kills=sum(p[1][0] > p[0][0] for _, p, _, _ in data),
                first_rifts=(sum(s[0] == "TF" for _, _, s, _ in data), len(data)),
                rifts=(sum(s.count("TF") for _, _, s, _ in data),
                       sum(len(s) for _, _, s, _ in data)),
                crystals=(sum(all_drops), 3 * len(all_drops)),
                majorities=(sum(n >= 2 for n in all_drops), len(all_drops)),
                last_majorities=(sum(n >= 2 for n in last), len(last)),
                last=(sum(last), 3 * len(last)), earlier=(sum(earlier), 3 * len(earlier)))


if __name__ == "__main__":
    data = list(matches())
    print("Game, (kills, deaths) by phase, Rift winners, TF crystals by episode")
    for row in data:
        print(*row)
    for label, value in totals(data).items():
        print(label, value)
    for split in (12, 14, 15):
        print("Ten minutes either side of minute", split, totals(matches(split))["phases"])
