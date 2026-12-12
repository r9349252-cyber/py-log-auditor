import unittest
from auditor.analyzer import parse_log_lines


class TestLogAnalyzer(unittest.TestCase):
    def test_counts_levels_and_top_errors(self):
        sample = [
            "2026-12-12 08:00:01 INFO svc1 Started",
            "2026-12-12 08:00:02 ERROR svc1 Disk full",
            "2026-12-12 08:00:03 ERROR svc1 Disk full",
            "2026-12-12 08:00:04 WARNING svc2 Slow query",
        ]
        result = parse_log_lines(sample)
        self.assertEqual(result["total_lines"], 4)
        self.assertEqual(result["level_counts"]["ERROR"], 2)
        self.assertEqual(result["top_errors"][0], ("Disk full", 2))

    def test_handles_blank_and_unmatched_lines(self):
        sample = ["", "malformed line", "2026-12-12 08:00:05 INFO app Ready"]
        result = parse_log_lines(sample)
        self.assertEqual(result["total_lines"], 2)
        self.assertEqual(result["unmatched_lines"], 1)


if __name__ == "__main__":
    unittest.main()
