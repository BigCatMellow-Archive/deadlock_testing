import unittest
from compare import count, episodes, matches, totals


class Comparison(unittest.TestCase):
    def test_boundaries(self):
        self.assertEqual(count([(299, 299), (300, 300), (899, 899), (900, 900)], 300, 900), 2)
        with self.assertRaises(ValueError):
            count([(899, 901)], 300, 900)

    def test_chronology_and_sides(self):
        rows = [dict(upper_times="", lower_times="31:01 31:01 31:03"),
                dict(upper_times="20:04 20:03", lower_times="20:04")]
        self.assertEqual(episodes(rows, "upper"), (2, 0))
        self.assertEqual(episodes(rows, "lower"), (1, 3))
        with self.assertRaises(ValueError):
            episodes(rows * 2, "upper")
        with self.assertRaises(ValueError):
            episodes([dict(upper_times="", lower_times="1:00")], "lower")

    def test_per_game(self):
        actual = {g: (p, ns) for g, p, _, ns in matches()}
        self.assertEqual(actual, {
            "Q1": ([(9, 13), (19, 5)], (2, 3)),
            "Q2": ([(15, 14), (14, 5)], (1, 3)),
            "C": ([(7, 9), (13, 6)], (3, 2, 3)),
            "F1": ([(4, 8), (7, 6)], (1, 0, 3, 2)),
            "F2": ([(10, 7), (13, 4)], (1, 3))})

    def test_published_totals(self):
        self.assertEqual(totals(matches()), dict(
            phases=[(45, 51), (66, 26)], fewer_deaths=5, more_kills=4,
            first_rifts=(1, 5), rifts=(9, 17), crystals=(27, 39),
            majorities=(9, 13), last_majorities=(5, 5), last=(14, 15), earlier=(13, 24)))
        self.assertEqual(totals(matches(12))["phases"], [(42, 42), (58, 38)])
        self.assertEqual(totals(matches(12))["fewer_deaths"], 4)
        self.assertEqual(totals(matches(14))["phases"], [(48, 51), (67, 26)])


if __name__ == "__main__":
    unittest.main()
