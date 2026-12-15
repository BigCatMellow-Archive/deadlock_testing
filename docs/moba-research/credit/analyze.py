"""Reproduce the scorecard study offline. Run with python analyze.py from any path."""
import csv
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.optimize import LinearConstraint, milp

ROOT = Path(__file__).resolve().parent


def table(name):
    with (ROOT / (name + ".csv")).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def bounds(kills, assists, threshold, solo=None):
    """Count possible kill patterns by killer and set of other credited players."""
    n = len(kills)
    options = [(i, subset) for i in range(n) if kills[i]
               for size in range(n)
               for subset in combinations([j for j in range(n) if i != j], size)]
    require(bool(options), "Zero kills leave the rate undefined")
    matrix = np.array([[i == j for i, _ in options] for j in range(n)] +
                      [[j in subset for _, subset in options] for j in range(n)], dtype=int)
    target = np.array([*kills, *assists])
    if solo is not None:
        solo_rows = [[i == j and not subset for i, subset in options] for j in range(n)]
        matrix = np.vstack([matrix, solo_rows])
        target = np.append(target, solo)
    score = np.array([1 + len(s) >= threshold for _, s in options], dtype=int)

    def solve(sign):
        result = milp(sign * score, integrality=1,
                      constraints=LinearConstraint(matrix, target, target),
                      options={"mip_rel_gap": 0.0})
        require(result.success, result.message)
        witness = np.rint(result.x).astype(int)
        require(np.all(witness >= 0) and np.array_equal(matrix @ witness, target),
                "Integer solution does not reproduce the scoreboard")
        value = int(score @ witness)
        require(abs(sign * result.fun - value) < 1e-6, "Objective mismatch")
        return value

    return solve(1), solve(-1)


def read_events(rows, teams, stats):
    found = []
    counts = [Counter() for _ in range(3)]
    for row in rows:
        minute, second = map(int, row["time"].split(":"))
        time = minute * 60 + second
        require(minute >= 0 and 0 <= second < 60 and (not found or time >= found[-1][0]),
                "Invalid timestamp or event order")
        k, v, others = row["killer"], row["victim"], row["assists"].split()
        credit = {k, *others}
        require(len(credit) == len(others) + 1 and teams[k] != teams[v] and
                all(teams[x] == teams[k] for x in credit), "Invalid credit")
        counts[0][k] += 1
        counts[1][v] += 1
        counts[2].update(others)
        found.append((time, teams[k], credit))
    for player, expected in stats.items():
        require(tuple(c[player] for c in counts) == expected, "Mismatch for " + player)
    return found


def series():
    players, events, sources = map(table, ["players", "events", "sources"])
    ids = [s["id"] for s in sources]
    require(len(set(ids)) == len(ids) and set(ids) == {p["id"] for p in players}
            and {s["id"] for s in sources if s["timeline"]} == {e["id"] for e in events},
            "Source coverage or duplicate ID")
    for source in sources:
        key = source["id"]
        league = key.startswith("L")
        n = 5 if league else 6
        roster = [p for p in players if p["id"] == key]
        teams = {p["player"]: p["team"] for p in roster}
        require(len(roster) == len(teams) == 2*n and sorted(Counter(teams.values()).values())
                == [n, n] and source["winner"] in teams.values(), key + " roster")
        stats = {p["player"]: tuple(int(p[m]) for m in ("kills", "deaths", "assists"))
                 for p in roster}
        require(all(min(row) >= 0 for row in stats.values()), key + " negative count")
        timeline = None
        if source["timeline"]:
            timeline = read_events([e for e in events if e["id"] == key], teams, stats)
        for team in sorted(set(teams.values())):
            names = [x for x in teams if teams[x] == team]
            kills, deaths, assists = zip(*(stats[x] for x in names))
            total = sum(kills)
            require(total == sum(stats[x][1] for x in teams if teams[x] != team),
                    key + " unmatched deaths, check source before extending sample")
            threshold = n // 2 + 1
            low, high = bounds(kills, assists, threshold)
            actual = ""
            extra = ["", ""]
            if league:
                solo = [int(p["solo"]) for p in roster if p["team"] == team]
                singles = Counter(e["killer"] for e in events if e["id"] == key and not e["assists"])
                require([singles[x] for x in names] == solo, "Solo credit mismatch")
                extra = bounds(kills, assists, threshold, solo)
                require(low <= extra[0] <= extra[1] <= high, "Invalid nested bounds")
            if timeline is not None:
                actual = sum(t == team and len(c) >= threshold for _, t, c in timeline)
                require((extra[0] if league else low) <= actual <= (extra[1] if league else high), "Timeline outside bounds")
            yield [key, team, int(team == source["winner"]), total, sum(assists),
                   f"{1+sum(assists)/total:.3f}", threshold, low, high, *extra, actual]


def main():
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow("id team won kills assists mean_credited threshold minimum maximum min_with_solo max_with_solo observed".split())
    writer.writerows(series())


if __name__ == "__main__":
    main()
