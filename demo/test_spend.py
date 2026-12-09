import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("spend.py")
HEADER = "date,category,amount,note\n"


class SpendTests(unittest.TestCase):
    def run_cli(self, csv_text=None):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "expenses.csv"
            if csv_text is not None:
                path.write_text(csv_text, encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(SCRIPT), str(path)],
                capture_output=True,
                text=True,
            )

    def test_totals_are_grouped_and_sorted_descending(self):
        result = self.run_cli(
            HEADER
            + '2026-09-01,Dining,9.10,"Soup, salad"\n'
            + "2026-09-02,Groceries,12.40,Produce\n"
            + "2026-09-03,Transport,5,Bus fare\n"
            + "2026-09-04,Groceries,3.65,Bread\n"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            result.stdout,
            "Groceries: 16.05\nDining: 9.10\nTransport: 5.00\nGrand total: 30.15\n",
        )

    def test_header_only_has_zero_total(self):
        result = self.run_cli(HEADER)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "Grand total: 0.00\n")

    def test_missing_file(self):
        result = self.run_cli()
        self.assertEqual(result.returncode, 1)
        self.assertIn("file not found", result.stderr)
        self.assertIn("expenses.csv", result.stderr)

    def test_bad_header_reports_first_line(self):
        result = self.run_cli("date,amount,category,note\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn("line 1: expected header", result.stderr)

    def test_bad_rows_report_physical_line_and_reason(self):
        valid_row = '2026-09-01,Dining,9.10,"Soup\nand salad"\n'
        cases = [
            ("2026-09-31,Dining,4,Lunch", "valid date"),
            ("20260902,Dining,4,Lunch", "valid date"),
            ("2026-09-02,,4,Lunch", "category is required"),
            ("2026-09-02,Dining,free,Lunch", "finite number"),
            ("2026-09-02,Dining,NaN,Lunch", "finite number"),
            ("2026-09-02,Dining,4", "four columns"),
            ('2026-09-02,Dining,4,"Lunch', "unexpected end of data"),
        ]
        for row, message in cases:
            with self.subTest(row=row):
                result = self.run_cli(HEADER + valid_row + row + "\n")
                self.assertEqual(result.returncode, 1)
                self.assertEqual(result.stdout, "")
                self.assertIn("line 4:", result.stderr)
                self.assertIn(message, result.stderr)
