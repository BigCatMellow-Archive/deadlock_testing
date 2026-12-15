"""Offline checks of the snapshot, optimization and selected interpretations."""
import unittest
from collections import Counter
from itertools import product

from analyze import bounds, read_events, series, table


class Study(unittest.TestCase):
    def test_snapshot(self):
        rows = list(series())
        self.assertEqual([list(r.values()) for r in table("results")],
                         [list(map(str, row)) for row in rows])
        self.assertEqual(len(table("players")), 86)
        self.assertEqual(len(table("events")), 104)
        self.assertEqual(sum(int(x["games"]) for x in table("sources")), 10)
        self.assertEqual(sum(r[3] for r in rows if r[0].startswith("D")), 304)
        for key in ("D1", "D2", "D3"):
            loser, winner = sorted((r for r in rows if r[0] == key), key=lambda r: r[2])
            self.assertGreater(winner[4]*loser[3], loser[4]*winner[3])
            self.assertLess(winner[7]*loser[3], loser[8]*winner[3])
            self.assertGreater(winner[8]*loser[3], loser[7]*winner[3])

    def test_capacity_and_solo(self):
        # Independent necessary conditions, tight for this frozen sample only.
        rows = list(series())
        for key, team, _, k, a, _, threshold, lo, hi, *_ in rows:
            ps = [p for p in table("players") if p["id"] == key and p["team"] == team]
            assists = [int(p["assists"]) for p in ps]
            credits = [int(p["kills"]) + int(p["assists"]) for p in ps]
            q = threshold - 1
            for m in range(lo):
                capacity = min(sum(min(c, m) for c in credits),
                               m + sum(min(c, m) for c in assists))
                self.assertLess(q*(k-m) + capacity, k+a)
            self.assertEqual(hi, min(k, a//q))
        league = [r for r in rows if r[0].startswith("L")]
        self.assertEqual(sum(r[8]-r[7] for r in league), 48)
        self.assertEqual(sum(r[10]-r[9] for r in league), 40)
        self.assertEqual(bounds([2, 1, 0], [0, 1, 1], 2, [1, 1, 0]), (1, 1))

    def test_pair(self):
        times = []
        for i in range(1, 6):
            ts = [r["time"] for r in table("events") if r["id"] == f"L{i}" and
                  {"Faker", "Oner"} <= {r["killer"], *r["assists"].split()}]
            times.append(ts)
        self.assertEqual(list(map(len, times)), [0, 9, 1, 6, 7])
        self.assertEqual(times[-1], ["6:26", "29:02", "29:07", "29:12",
                                     "29:17", "31:21", "31:24"])

    def test_small_exact(self):
        # Exhaust every assignment of 3 kills with fixed killers and 3 players.
        groups = {}
        for choices in product(range(4), repeat=3):
            counts = Counter()
            majority = 0
            for killer, mask in zip([0, 0, 1], choices):
                others = [i for i in range(3) if i != killer]
                counts.update(x for j, x in enumerate(others) if mask & (1 << j))
                majority += mask != 0
            groups.setdefault(tuple(counts[i] for i in range(3)), []).append(majority)
        for assists, values in groups.items():
            self.assertEqual(bounds([2, 1, 0], assists, 2), (min(values), max(values)))

    def test_bad_inputs(self):
        with self.assertRaises(ValueError):
            bounds([1, 0], [1, 0], 2)
        event = dict(time="1:01", killer="a", victim="b", assists="a")
        with self.assertRaises(ValueError):
            read_events([event], {"a": 1, "b": 2}, {})
        with self.assertRaises(ValueError):
            read_events([], {"a": 1}, {"a": (1, 0, 0)})


if __name__ == "__main__":
    unittest.main()
