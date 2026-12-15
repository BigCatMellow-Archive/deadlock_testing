"""Checks for the frozen APAC extract and interval handling."""
from collections import Counter
from statistics import median
import unittest
from analyze import GAMES, intervals, quiet, read, seconds, souls, study


class Rifts(unittest.TestCase):
    def test_scoreboards(self):
        groups = {"D1": ["Q1", "Q2"], "D2": ["C"], "D3": ["F1", "F2"]}
        players = read("../credit/players.csv")
        for series, games in groups.items():
            for tf in (True, False):
                rows = [r for r in players if r["id"] == series and
                        (r["team"] == "Team Focus") == tf]
                self.assertEqual(sum(int(r["kills"]) for r in rows),
                                 sum(GAMES[g][2 if tf else 3] for g in games))
        self.assertEqual(sum(len(list(intervals(r["markers"]))) for r in read("deaths.csv")), 304)

    def test_timing(self):
        spans = list(intervals("4@1:10-1:50"))
        self.assertEqual(quiet(spans, 90, 10), "unknown")
        self.assertEqual(quiet(spans, 90, 20), "no")
        self.assertEqual(quiet(spans, 130, 10), "yes")
        self.assertEqual(list(intervals("2@28:00-28:00")), [(1680,1680)] * 2)
        with self.assertRaises(ValueError):
            seconds("12:60")

    def test_results(self):
        rows = list(study())
        self.assertEqual(len(rows), 17)
        self.assertEqual(min(r[4] for r in rows), 484)
        self.assertEqual(median(r[4] for r in rows), 4200)
        self.assertEqual(sum(r[5] < 0 for r in rows), 7)
        self.assertEqual(sum(r[6] > 0 for r in rows), 15)
        self.assertTrue(all(r[6] == sum(r[3:6]) for r in rows))
        self.assertEqual([Counter(r[i] for r in rows)["yes"] for i in [8,9,10]], [7,5,2])
        self.assertEqual([(r[0], r[1]) for r in rows if r[10]=="yes"],
                         [("C", "26:04"), ("F2", "20:28")])
        self.assertEqual([sum(r[i] > 0 for r in rows) for i in [3,4,5]], [10,17,10])

    def test_retention(self):
        rows = list(study())
        self.assertEqual([(r[0],r[1]) for r in rows if r[4]+r[5] <= 0],
                         [("Q2","12:58"), ("F2","20:28")])
        self.assertEqual([r[4]+r[5] for r in rows if r[10]=="yes"], [2100,-1400])
        self.assertTrue(all(r[4] > 200 and abs(r[5]) > 200 for r in rows))
        context = read("context.csv")
        self.assertCountEqual([(r["game"], r["side"]) for r in context],
                              [(g,t) for g,v in GAMES.items() for t in ("TF",v[1])])
        for game, clock, *rest in rows:
            if rest[-1] != "yes":
                continue
            for r in context:
                if r["game"] == game:
                    for col in ("guardians","walkers","rejuvenator_groups"):
                        for ts in r[col].split():
                            self.assertGreater(abs(seconds(ts)-seconds(clock)), 60)

    def test_crossover(self):
        points = {r["time"]: souls(r["lead_tf"]) for r in read("crossover.csv")}
        self.assertEqual((points["20:31"], points["20:34"]), (-144,681))
        r = next(r for r in read("windows.csv") if r["game"]=="C" and r["clock"]=="20:43")
        for col, label in [("before15","b15"), ("after15","a15"), ("after60","a60")]:
            self.assertEqual(points[r[col]], souls(r["lead_"+label]))


if __name__ == "__main__":
    unittest.main()
