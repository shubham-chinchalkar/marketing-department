import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import scorecard as sc  # noqa: E402

HEADER = ["Week commencing (Monday)", "Audience reached", "New followers", "New leads",
          "Sales conversations", "New customers", "Cost per lead", "Pieces of content"]


def grid(weeks, targets=(20000, 150, 25, 6, 2, 15, 7)):
    labels = ["Audience reached (impressions)", "New followers and subscribers", "New leads (enquiries)",
              "Sales conversations booked", "New customers", "Cost per lead (£, if you run ads)",
              "Pieces of content published"]
    rows = [["Weekly scorecard"], ["Number", "Target"]]
    rows += [[l, t] for l, t in zip(labels, targets)]
    rows += [[], ["Weekly log"], HEADER]
    for i, w in enumerate(weeks):
        rows.append([f"2027-01-{4 + 7 * i:02d}"] + list(w))
    return rows


# Same eight-week example used to check the workbook by hand.
WEEKS = [(18000, 130, 20, 5, 2, 14, 6), (19000, 140, 22, 5, 2, None, 7), (20000, 150, 24, 6, 2, 15, 7),
         (21000, 160, 26, 6, 2, None, 7), (20500, 150, 25, 6, 2, 16, 7), (8000, 148, 10, 2, 1, None, 7),
         (20000, 150, 24, 6, 2, 15, 7)]


class ScorecardTests(unittest.TestCase):
    def test_latest_and_baseline_exclude_latest(self):
        r = sc.analyse(grid(WEEKS))
        self.assertEqual(r.weeks_logged, 7)
        m = r.metrics["reach"]
        self.assertEqual(m["latest"], 20000)
        self.assertEqual(m["last_week"], 8000)
        self.assertEqual(m["baseline"], 17375)  # (20000+21000+20500+8000)/4, weeks 3 to 6

    def test_blank_cost_per_lead_weeks_do_not_misalign(self):
        r = sc.analyse(grid(WEEKS))
        m = r.metrics["cpl"]
        self.assertEqual(m["latest"], 15)
        self.assertIsNone(m["last_week"])
        self.assertEqual(m["baseline"], 15.5)

    def test_status_thresholds(self):
        r = sc.analyse(grid(WEEKS))
        self.assertEqual(r.metrics["leads"]["status"], "Watch")      # 24 vs target 25
        self.assertEqual(r.metrics["reach"]["status"], "On track")
        self.assertEqual(sc._status(19, 15, True), "Off track")      # lower is better
        self.assertEqual(sc._status(17, 15, True), "Watch")

    def test_small_numbers_are_not_flagged_as_percentages(self):
        weeks = [(1000, 10, 5, 2, 2, None, 3)] * 5 + [(1000, 10, 5, 1, 1, None, 3)]
        r = sc.analyse(grid(weeks))
        self.assertIn("Small numbers", r.metrics["customers"]["flag"])
        self.assertNotIn("Down 25%", r.metrics["customers"]["flag"])

    def test_big_drop_is_flagged(self):
        weeks = [(20000, 150, 25, 6, 2, 15, 7)] * 5 + [(9000, 150, 25, 6, 2, 15, 7)]
        r = sc.analyse(grid(weeks))
        self.assertEqual(r.metrics["reach"]["flag"], "Down 25%+")

    def test_wrong_way_three_weeks(self):
        weeks = [(20000, 150, 25, 6, 2, 15, 7)] * 2 + [(20000, 150, 25, 6, 2, 15, 7),
                 (19000, 150, 25, 6, 2, 15, 7), (18000, 150, 25, 6, 2, 15, 7), (17000, 150, 25, 6, 2, 15, 7)]
        r = sc.analyse(grid(weeks))
        self.assertIn("Wrong way 3 weeks", r.metrics["reach"]["flag"])

    def test_zero_suggests_tracking_problem(self):
        weeks = [(20000, 150, 25, 6, 2, 15, 7)] * 5 + [(20000, 150, 0, 6, 2, 15, 7)]
        r = sc.analyse(grid(weeks))
        self.assertIn("check tracking", r.metrics["leads"]["flag"])

    def test_weakest_step_is_compared_with_its_own_history(self):
        # Reach to followers is tiny but normal; leads to conversations falls hard.
        base = (20000, 150, 25, 10, 4, 15, 7)
        weeks = [base] * 5 + [(20000, 150, 25, 4, 4, 15, 7)]
        r = sc.analyse(grid(weeks))
        self.assertEqual(r.weakest_step, "Leads to conversations")

    def test_top_of_funnel_not_blamed_just_for_being_small(self):
        weeks = [(20000, 150, 25, 6, 2, 15, 7)] * 6
        r = sc.analyse(grid(weeks))
        self.assertIsNone(r.weakest_step)

    def test_too_few_weeks(self):
        r = sc.analyse(grid(WEEKS[:3]))
        self.assertIsNone(r.metrics["reach"]["baseline"])
        self.assertTrue(r.notes)

    def test_csv_round_trip_and_example_row_workbook_shape(self):
        import csv, io
        buf = io.StringIO()
        csv.writer(buf).writerows(grid(WEEKS))
        r = sc.analyse(sc.rows_from_csv_text(buf.getvalue()))
        self.assertEqual(r.weeks_logged, 7)
        self.assertIn("| Audience reached |", sc.to_markdown(r))

    def test_missing_log_gives_clear_error(self):
        with self.assertRaises(ValueError):
            sc.parse([["nothing here"]])


if __name__ == "__main__":
    unittest.main()
