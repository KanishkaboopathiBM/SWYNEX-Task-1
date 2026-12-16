
import unittest
import csv
import tempfile
from pathlib import Path

from src.validate_data import validate_data


class TestDataValidation(unittest.TestCase):

    def run_test(self, rows):
        with tempfile.TemporaryDirectory() as temp:
            input_file = Path(temp) / "input.csv"
            output_file = Path(temp) / "output.csv"

            with open(input_file, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "run_id", "stage", "status",
                    "duration_seconds", "version"
                ])
                writer.writerows(rows)

            return validate_data(input_file, output_file)

    def test_valid_data(self):
        self.assertTrue(self.run_test([
            ["RUN-001", "processing", "pending", 20, "Version 1"]
        ]))

    def test_duplicate_run_id(self):
        self.assertFalse(self.run_test([
            ["RUN-001", "processing", "pending", 20, "Version 1"],
            ["RUN-001", "complete", "closed", 30, "Version 2"]
        ]))

    def test_negative_duration(self):
        self.assertFalse(self.run_test([
            ["RUN-002", "processing", "pending", -10, "Version 1"]
        ]))

    def test_empty_data(self):
        with tempfile.TemporaryDirectory() as temp:
            input_file = Path(temp) / "input.csv"
            output_file = Path(temp) / "output.csv"

            input_file.write_text("")

            self.assertFalse(validate_data(input_file, output_file))


if __name__ == "__main__":
    unittest.main()
