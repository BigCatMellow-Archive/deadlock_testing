"""Join Rift and Walker clocks, then solve an independent two-threat example."""
import csv
from pathlib import Path
from itertools import product
from collections import Counter
from decimal import Decimal

ROOT = Path(__file__).resolve().parent


def rows(name):
    with (ROOT / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def seconds(clock):
    m, s = map(int, clock.split(":"))
    if m < 0 or not 0 <= s < 60:
        raise ValueError(clock)
    return 60 * m + s


def souls(lead):
    return int(1000 * Decimal(lead[:-1])) if lead.endswith("k") else int(lead)


def join():
    structures = {}
    for row in rows("../rifts/context.csv"):
        key = row["game"], row["side"]
        times = [seconds(x) for x in row["walkers"].split()]
        if key in structures or len(times) > 3 or times != sorted(times):
            raise ValueError(row)
        structures[key] = times
    seen = set()
    for row in rows("../rifts/windows.csv"):
        game, clock, side = row["game"], row["clock"], row["side"]
        if (game, clock) in seen or side not in ("TF", row["opponent"]):
            raise ValueError(row)
        seen.add((game, clock))
        other = row["opponent"] if side == "TF" else "TF"
        t = seconds(clock)
        record = dict(game=game, rift=clock, side=side, other=other)
        for label, team in (("enemy", other), ("own", side)):
            offsets = [x - t for x in structures[game, team]]
            if 0 in offsets:
                raise ValueError("simultaneous events require review")
            record[label + "_remaining"] = 3 - sum(d < 0 for d in offsets)
            record[label + "_offsets"] = offsets
        sign = 1 if side == "TF" else -1
        record["swing"] = sign * (souls(row["lead_a60"]) - souls(row["lead_b15"]))
        yield record


def events(data, start, stop, label):
    """One row per structure in the inclusive interval, indexed by exact clock."""
    for row in data:
        for delta in row[label + "_offsets"]:
            if start <= delta <= stop:
                t = seconds(row["rift"]) + delta
                yield row["game"], row["rift"], f"{t//60}:{t%60:02d}", label, delta


def review(data):
    matches = {(r["game"], r["rift"]): r for r in data}
    for obs in rows("broadcast.csv"):
        row = matches[obs["game"], obs["rift"]]
        label = "own" if row["side"] == obs["owner"] else "enemy"
        if {obs["owner"], obs["credit"]} != {row["side"], row["other"]}:
            raise ValueError(obs)
        if (obs["credit"] == row["side"]) != (label == "enemy"):
            raise ValueError(obs)
        delta = seconds(obs["walker"]) - seconds(obs["rift"])
        if delta not in row[label + "_offsets"] or not 0 < delta <= 30:
            raise ValueError(obs)
        if label == "own":
            result = "countertrade"
        elif obs["walker_lane"] == "center":
            result = "different lane"
        elif obs["rift_lane"] == obs["walker_lane"] and obs["rift_lane"] in ("left", "right"):
            result = "same lane"
        else:
            raise ValueError("unclassified lane")
        yield obs["game"], obs["rift"], delta, result, row["swing"]


# Hypothetical seconds and utilities. S = side, M = middle.
# Each plan is idle, one job, or both orders. The same job cannot be assigned twice.
def replies(mid_deadline, backup_mid=8, transfer=3):
    if min(mid_deadline, backup_mid, transfer) < 0:
        raise ValueError("negative time")
    deadline = {"S": 5, "M": mid_deadline}
    work = {"S": 2, "M": 1}
    loss = {"S": 5, "M": 8}
    arrivals = ({"S": 2, "M": 3}, {"S": 6, "M": backup_mid})
    for plans in product(("", "S", "M", "SM", "MS"), repeat=2):
        if set(plans[0]) & set(plans[1]):
            continue
        finished = {}
        for plan, first in zip(plans, arrivals):
            t = 0
            for i, job in enumerate(plan):
                t = (first[job] if i == 0 else t + transfer) + work[job]
                finished[job] = t
        if all(t <= deadline[j] for j, t in finished.items()):
            yield sum(v for j, v in loss.items() if j not in finished), plans


if __name__ == "__main__":
    data = list(join())
    for label in ("enemy", "own"):
        print(label, "remaining", Counter(r[label + "_remaining"] for r in data))
        for horizon in (15, 20, 25, 30, 45, 60):
            before = list(events(data, -horizon, -1, label))
            after = list(events(data, 1, horizon, label))
            print(horizon, "before", len(before), "after", len(after))
        print(*events(data, -30, 30, label), sep="\n")
    print("Reviewed cases (swing from about -15 to +60)")
    print(*review(data), sep="\n")
    for middle, backup, transit in [(8, 8, 3), (7, 8, 3), (7, 6, 3), (7, 8, 2)]:
        print("Model", middle, backup, transit, "best", min(replies(middle, backup, transit)))
