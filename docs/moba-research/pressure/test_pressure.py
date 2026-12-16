import unittest
from pressure import events, join, replies, review, rows


class Pressure(unittest.TestCase):
    def setUp(self):
        self.data = list(join())

    def test_opportunities(self):
        self.assertEqual(len(self.data), 17)
        self.assertEqual(sum(r["enemy_remaining"] > 0 for r in self.data), 13)
        self.assertEqual(sum(r["own_remaining"] > 0 for r in self.data), 15)
        exhausted = [(r["game"], r["rift"]) for r in self.data if not r["enemy_remaining"]]
        self.assertEqual(exhausted, [("Q2", "26:59"), ("C", "26:04"),
                                     ("F1", "34:48"), ("F1", "41:42")])

    def test_horizons(self):
        for side, expected in (("enemy", [0, 2, 3, 5, 5, 5]), ("own", [1] * 6)):
            actual = [len(list(events(self.data, 1, h, side))) for h in (15, 20, 25, 30, 45, 60)]
            self.assertEqual(actual, expected)
            after = list(events(self.data, 1, 60, side))
            self.assertEqual(len({x[:2] for x in after}), len(after))
        self.assertEqual(list(events(self.data, -30, -1, "enemy")),
                         [("Q1", "19:35", "19:20", "enemy", -15)])
        self.assertEqual(list(events(self.data, -30, -1, "own")),
                         [("Q2", "19:52", "19:41", "own", -11)])

    def test_broadcast_subset(self):
        cases = list(review(self.data))
        expected = {(g, r, t) for side in ("enemy", "own")
                    for g, r, t, _, _ in events(self.data, 1, 30, side)
                    if g in ("C", "F1", "F2")}
        self.assertEqual({(o["game"], o["rift"], o["walker"]) for o in rows("broadcast.csv")},
                         expected)
        self.assertEqual(cases, [("C", "12:03", 17, "same lane", 5619),
                                 ("F1", "20:22", 28, "different lane", 8300),
                                 ("F2", "26:03", 15, "countertrade", 5100)])

    def test_pressure_example(self):
        self.assertEqual(min(replies(8)), (0, ("SM", "")))
        self.assertEqual(min(replies(7)), (5, ("M", "")))
        self.assertEqual(min(replies(7, backup_mid=6)), (0, ("S", "M")))
        self.assertEqual(min(replies(7, transfer=2)), (0, ("SM", "")))
        self.assertIn((13, ("", "")), list(replies(7)))

    def test_closed_form(self):
        # A is the only possible side defender. To save both, A must go
        # side-first, or B must finish middle. A doing middle first finishes
        # side no earlier than second 6 even with zero transfer.
        for d in range(4, 13):
            for b in range(4, 11):
                for t in range(6):
                    expected = 0 if min(5 + t, b + 1) <= d else 5
                    self.assertEqual(min(replies(d, b, t))[0], expected)


if __name__ == "__main__":
    unittest.main()
