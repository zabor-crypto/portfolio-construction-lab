import unittest

from portfolio_demo import OBSERVATIONS, allocate


class PortfolioDemoTest(unittest.TestCase):
    def test_weights_are_feasible_and_screen_is_visible(self):
        result = allocate(OBSERVATIONS, cutoff=6)
        self.assertEqual(result["aligned_dates"], list(range(1, 7)))
        self.assertEqual(set(result["screened"]), {"north_copy", "sparse"})
        self.assertEqual(set(result["weights"]), {"north", "east", "west"})
        self.assertAlmostEqual(sum(result["weights"].values()), 1.0)
        self.assertTrue(all(.2 <= value <= .6 for value in result["weights"].values()))

    def test_future_values_do_not_change_allocation(self):
        future = {name: series | {7: 99.0} for name, series in OBSERVATIONS.items()}
        self.assertEqual(allocate(future, 6), allocate(OBSERVATIONS, 6))

    def test_perfect_negative_correlation_can_hedge(self):
        series = {1: 1.0, 2: -1.0, 3: 2.0, 4: -2.0}
        inverse = {day: -value for day, value in series.items()}
        result = allocate({"signal": series, "inverse": inverse}, cutoff=4)
        self.assertEqual(result["screened"], {})
        self.assertEqual(result["weights"], {"inverse": .5, "signal": .5})
        self.assertEqual(result["sample_variance"], 0.0)

    def test_inadequate_alignment_fails(self):
        example = {"a": {1: 1, 2: 3, 3: 5, 4: 7}, "b": {4: 1, 5: 2, 6: 3, 7: 4}}
        with self.assertRaisesRegex(ValueError, "common dates"):
            allocate(example, 7)
