"""Public checks for the synthetic example. Run with python -m unittest -v."""

from itertools import permutations
import unittest

from replay_demo import Delivery, EXAMPLE, replay


class ReplayTests(unittest.TestCase):
    def test_walkthrough(self):
        trace = replay(EXAMPLE)
        self.assertEqual([s.decision for s in trace],
                         ["applied", "duplicate", "applied", "conflict", "blocked"])
        self.assertEqual([s.balance for s in trace], [3, 3, 6, 6, 6])

    def test_empty_stream(self):
        self.assertEqual(replay([]), [])

    def test_identical_amounts_with_independent_names(self):
        items = [Delivery(name, 3) for name in "ABC"]
        self.assertEqual(replay(items)[-1].balance, 9)

    def test_retry_storm(self):
        trace = replay([Delivery("A", 3)] * 1_000)
        self.assertEqual(sum(s.decision == "applied" for s in trace), 1)
        self.assertTrue(all(s.balance == 3 for s in trace))

    def test_interleavings_without_conflicts(self):
        originals = [Delivery("A", 2), Delivery("B", 5), Delivery("C", 7)]
        for stream in permutations(originals * 2):
            trace = replay(stream)
            self.assertEqual(trace[-1].balance, 14)
            self.assertEqual(sum(s.decision == "duplicate" for s in trace), 3)

    def test_conflict_does_not_replace_original_or_clear_halt(self):
        trace = replay(EXAMPLE + (Delivery("A", 3), Delivery("D", 8)))
        self.assertEqual([s.decision for s in trace[-2:]], ["duplicate", "blocked"])
        self.assertEqual(trace[-1].balance, 6)

    def test_order_matters_when_deliveries_conflict(self):
        a, b = Delivery("A", 3), Delivery("A", 4)
        self.assertEqual(replay([a, b])[-1].balance, 3)
        self.assertEqual(replay([b, a])[-1].balance, 4)

    def test_replay_does_not_reuse_process_state(self):
        self.assertEqual(replay(EXAMPLE), replay(iter(EXAMPLE)))
        self.assertEqual(replay([Delivery("C", 2)])[0].decision, "applied")

    def test_invalid_input(self):
        for bad in (Delivery(" ", 1), Delivery("A", True), Delivery("A", 0),
                    Delivery("A", -2), Delivery("A", 1.5)):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                replay([bad])


if __name__ == "__main__":
    unittest.main()
