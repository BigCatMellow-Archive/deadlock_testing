import unittest
from copy import deepcopy
from signals import collisions, evaluate, forecasts, loss, read, samples, summary


class Evidence(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = read("assignments.csv")
        cls.games = read("../options/games.csv")
        cls.scores = list(evaluate())

    def test_coverage(self):
        self.assertEqual(len(list(samples(self.rows, self.games))), 22)
        for field, replacement in (("player", ""), ("hero", self.rows[1]["hero"]), ("team", "x")):
            bad = deepcopy(self.rows)
            bad[0][field] = replacement
            with self.assertRaises(ValueError):
                list(samples(bad, self.games))
        with self.assertRaises(ValueError):
            list(samples(self.rows[12:], self.games))

    def test_chronology_and_mask(self):
        self.assertEqual(self.scores, list(evaluate(records=self.rows[::-1])))
        altered = deepcopy(self.rows)
        a, b = altered[-1], altered[-2]
        a["player"], b["player"] = b["player"], a["player"]
        after = list(evaluate(records=altered))
        self.assertEqual(self.scores[:-6], after[:-6])
        self.assertNotEqual(self.scores[-6:], after[-6:])
        for rows in (altered, self.rows):
            _, _, actual, history = list(samples(rows, self.games))[-1]
            prediction = forecasts(sorted(actual.values()), sorted(actual), history)
            if rows is altered:
                saved = prediction
            else:
                self.assertEqual(saved, prediction)

    def test_probability(self):
        separate, joint = forecasts(["A", "B"], ["x", "y"], [{"x": "A", "y": "B"}])
        self.assertAlmostEqual(separate["x"]["A"], 2/3)
        self.assertAlmostEqual(joint["x"]["A"], 4/5)
        self.assertAlmostEqual(loss({"A":1, "B":0}, "B"), 2)
        for _, _, actual, history in samples(self.rows, self.games):
            a, b = forecasts(sorted(actual.values()), sorted(actual), history)
            for model in (a, b):
                for row in model.values():
                    self.assertAlmostEqual(sum(row.values()), 1)
                    if not history:
                        self.assertAlmostEqual(loss(row, next(iter(row))), 5/6)
            for player in actual.values():
                self.assertAlmostEqual(sum(row[player] for row in b.values()), 1)

    def test_switch_bound(self):
        self.assertEqual(collisions(self.scores), {
            ("148439288", "GS", "DiscoVirtuoso"): ["Billy", "Viscous"],
            ("152324662", "TF", "FONO"): ["Lash", "Venator"],
            ("152324662", "TF", "SUNDAYY"): ["Mirage", "Pocket"],
            ("152343093", "AUSKR", "Decay"): ["Lash", "Shiv"]})

    def test_results(self):
        self.assertEqual(summary(self.scores), (132, dict(new=77, absent=1, same=40, switch=14),
                                                0.76532, 0.74563))
        for alpha in (0.25, 0.5, 2, 4):
            *_, direct, joint = summary(list(evaluate(alpha)))
            self.assertLess(joint, direct)
        for match, hero, expected in [("152324662", "Lash", 0.148898),
                                      ("152343093", "Infernus", 0.236951)]:
            row, = [r for r in self.scores if r["match_id"] == match and r["hero"] == hero]
            self.assertAlmostEqual(row["joint_p"], expected, places=6)


if __name__ == "__main__":
    unittest.main()
