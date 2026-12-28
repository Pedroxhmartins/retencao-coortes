import unittest

from gerar import analyze, sample


class Cohorts(unittest.TestCase):
    def test_duplicates_cancellations_and_cutoff(self):
        result = analyze([
            ("A", "2025-12-01", "paid"), ("B", "2025-12-01", "paid"),
            ("B", "2026-01-05", "cancelled"), ("A", "2026-01-03", "paid"),
            ("A", "2026-01-06", "paid"), ("C", "2026-04-01", "paid")
        ], "2026-03")
        self.assertEqual(result, [{"month": "2025-12", "size": 2,
                                   "values": [2, 1, 0, 0, None, None]}])

    def test_return_after_gap(self):
        rows = [("A", "2026-01-05", "paid"), ("A", "2026-03-04", "paid")]
        self.assertEqual(analyze(rows, "2026-03")[0]["values"][:3], [1, 0, 1])

    def test_sample(self):
        rows = analyze(sample(), "2026-06")
        self.assertEqual(len(rows), 6)
        for i, row in enumerate(rows):
            self.assertEqual(row["size"], row["values"][0])
            self.assertEqual(row["values"].count(None), i)
            for count in row["values"]:
                if count is not None:
                    self.assertTrue(0 <= count <= row["size"])

    def test_empty(self):
        self.assertEqual(analyze([], "2026-06"), [])
