"""Checks of the extract, timing bounds and hypothetical game, using only Python."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import unittest
from options import episodes, gap_bounds, measure, mix, read, report, timing, value


class Timing(unittest.TestCase):
    def test_coverage(self):
        games = read("games.csv")
        self.assertEqual(len(games), 11)
        self.assertEqual([g["match_id"] for g in games if g["status"] == "missing"],
                         ["147421263", "147436408", "147450517"])
        self.assertEqual({r[1] for r in episodes()},
                         {g["match_id"] for g in games if g["status"] == "chart"})

    def test_prior_chart(self):
        games = {g["match_id"]: g for g in read("games.csv") if g["event"] == "6"}
        observed = defaultdict(list)
        for r in read("claims.csv"):
            g = games.get(r["match_id"])
            if not g:
                continue
            game = g["stage"] + (g["game"] if g["stage"] != "C" else "")
            for side in ("upper", "lower"):
                times = r[side + "_times"].split()
                if times:
                    observed[game, g[side]].append(times[0])
        self.assertEqual(observed, {(r["game"], r["side"]): r["rejuvenator_groups"].split()
                                    for r in read("../rifts/context.csv")})

    def test_counts(self):
        data = list(episodes())
        self.assertEqual(gap_bounds(data), ((16, 2, 0), (10, 5, 3)))
        self.assertEqual(gap_bounds(data, 1), ((8, 8, 2), (2, 8, 8)))
        for event, n, wins, ties, losses, delayed in [
                ("6", 13, 4, 2, 0, [2, 6]), ("5", 5, 0, 1, 2, [0, 2])]:
            result = report([r for r in data if r[0] == event])
            self.assertEqual(result["episodes"], n)
            self.assertEqual(result["at_least_two"], delayed)
            self.assertEqual([result["outcome"].get(k, 0) for k in
                              ("split_first_majority", "split_tie", "split_first_minority")],
                             [wins, ties, losses])

    def test_missing_and_ties(self):
        with self.assertRaises(ValueError):
            measure(dict(upper_times="1:01", lower_times="1:01"))
        self.assertEqual(measure(dict(upper_times="1:01 1:01", lower_times="1:01")),
                         (61, 0, 0, "split_tie"))

    def test_information(self):
        self.assertEqual(value(F(1, 2), F(4, 5)), (2, F(16, 5)))
        self.assertEqual(value(F(9, 10), F(4, 5)), (F(18, 5), F(18, 5)))
        for p, a in product(range(11), repeat=2):
            now, after = value(F(p, 10), F(a, 10))
            self.assertTrue(now <= after <= 4)

    def test_equilibrium(self):
        game = timing()
        early, rush, v = mix(game)
        self.assertEqual((early, rush, v), (F(12, 17), F(6, 17), F(40, 17)))
        for measured, rushed in game:
            self.assertEqual((1-rush)*measured + rush*rushed, v)
        for now, wait in zip(*game):
            self.assertEqual(early*now + (1-early)*wait, v)
        self.assertEqual(max(map(min, game)), 2)


if __name__ == "__main__":
    unittest.main()
