"""Forecast hidden player assignments using only earlier games and two unordered sets."""
import csv
from collections import Counter, defaultdict
from itertools import permutations
from math import prod
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parent


def read(path):
    with (ROOT / path).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def samples(records, manifest):
    matches = defaultdict(list)
    for r in records:
        matches[r["match_id"]].append(r)
    if len(matches) != len(manifest) or set(matches) != {m["match_id"] for m in manifest}:
        raise ValueError("match coverage")
    history = defaultdict(list)
    for game in sorted(manifest, key=lambda g: (g["date"], "QCF".index(g["stage"]), int(g["game"]))):
        rows = matches[game["match_id"]]
        if any(not r[k].strip() for r in rows for k in ("player", "hero", "team")):
            raise ValueError("empty label")
        if len(rows) != 12 or any(len({r[k] for r in rows}) != 12 for k in ("player", "hero")):
            raise ValueError("duplicate or missing assignment")
        for team in (game["upper"], game["lower"]):
            actual = {r["hero"]: r["player"] for r in rows if r["team"] == team}
            if len(actual) != 6:
                raise ValueError("team size")
            yield game, team, actual, tuple(history[team])
            history[team].append(actual)


def forecasts(players, heroes, history, alpha=1):
    """Add alpha per player. Joint model weights a permutation by its product of counts."""
    if alpha <= 0:
        raise ValueError("positive smoothing required")
    counts = Counter((h, p) for lineup in history for h, p in lineup.items())
    weights = {(h,p): counts[h,p]+alpha for h in heroes for p in players}
    direct = {}
    for h in heroes:
        total = sum(weights[h,p] for p in players)
        direct[h] = {p: weights[h,p]/total for p in players}
    combined = {h: Counter() for h in heroes}
    mass = 0
    for perm in permutations(players):
        w = prod(weights[h,p] for h,p in zip(heroes, perm))
        mass += w
        for h,p in zip(heroes, perm):
            combined[h][p] += w
    return direct, {h: {p: combined[h][p]/mass for p in players} for h in heroes}


def loss(prob, truth):
    return sum((v - (p == truth))**2 for p, v in prob.items())


def evaluate(alpha=1, records=None):
    records = read("assignments.csv") if records is None else records
    for game, team, actual, history in samples(records, read("../options/games.csv")):
        players, heroes = sorted(actual.values()), sorted(actual)
        direct, joint = forecasts(players, heroes, history, alpha)
        for h in heroes:
            last = next((r[h] for r in reversed(history) if h in r), None)
            truth = actual[h]
            kind = ("new" if last is None else "absent" if last not in players
                    else "same" if last == truth else "switch")
            yield dict(match_id=game["match_id"], event=game["event"], team=team, hero=h,
                       truth=truth, last=last, kind=kind, history=len(history),
                       direct=loss(direct[h],truth), joint=loss(joint[h],truth),
                       direct_p=direct[h][truth], joint_p=joint[h][truth])


def collisions(rows):
    """Minimum changes among eligible repeats, conditional on the two current sets."""
    groups = defaultdict(list)
    for r in rows:
        if r["kind"] in ("same", "switch"):
            groups[r["match_id"], r["team"], r["last"]].append(r["hero"])
    return {key: sorted(heroes) for key, heroes in groups.items() if len(heroes) > 1}


def summary(rows):
    return (len(rows), dict(Counter(r["kind"] for r in rows)),
            *(round(mean(r[k] for r in rows), 5) for k in ("direct", "joint")))


if __name__ == "__main__":
    data = list(evaluate())
    print("n, prior categories, separate Brier, joint Brier. Uniform baseline", 5/6)
    print("all", summary(data))
    print("noninitial", summary([r for r in data if r["history"]]))
    conflicts = collisions(data)
    print("conflicts", conflicts)
    print("minimum changes", sum(len(heroes)-1 for heroes in conflicts.values()))
    for kind in ("new", "same", "switch", "absent"):
        print(kind, summary([r for r in data if r["kind"] == kind]))
    for r in data:
        if r["team"] == "TF" and r["match_id"] in ("152324662", "152343093"):
            print(r["match_id"], r["hero"], r["truth"], r["direct_p"], r["joint_p"])
    for event in ("5","6"):
        print("event", event, summary([r for r in data if r["event"] == event]))
    for team in sorted({r["team"] for r in data}):
        print(team, summary([r for r in data if r["team"] == team]))
    for alpha in (0.25, 0.5, 1, 2, 4):
        print("alpha", alpha, summary(list(evaluate(alpha))))
    for r in data:
        if r["kind"] in ("absent","switch"):
            print(r["match_id"], r["team"], r["hero"], r["kind"], r["last"], "->", r["truth"])
