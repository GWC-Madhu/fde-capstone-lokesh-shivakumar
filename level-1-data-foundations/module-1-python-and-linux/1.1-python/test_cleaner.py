import csv
import json
import tempfile
import unittest
from pathlib import Path

from cleaner import CustomerCleaner


class TestCustomerCleaner(unittest.TestCase):
    def test_sample(self):
        with tempfile.TemporaryDirectory() as folder:
            output = Path(folder) / "customers.json"
            cleaner = CustomerCleaner("customers.csv", output)
            with self.assertLogs(level="WARNING") as logs:
                self.assertEqual(cleaner.clean(), (5, 5))
            with open(output, encoding="utf-8") as file:
                customers = json.load(file)
            self.assertEqual(len(customers), 5)
            self.assertEqual(customers[0]["First Name"], "Asha")
            self.assertEqual(customers[0]["Email"], "Asha@example.org")
            self.assertEqual(len({row["Customer Id"] for row in customers}), 5)
            for reason in ("Missing First Name", "Invalid email",
                           "Duplicate customer ID", "Invalid subscription date",
                           "Missing Country"):
                self.assertTrue(any(reason in line for line in logs.output))

    def test_missing_file(self):
        with tempfile.TemporaryDirectory() as folder:
            cleaner = CustomerCleaner(Path(folder) / "missing.csv",
                                      Path(folder) / "output.json")
            with self.assertRaises(FileNotFoundError):
                cleaner.clean()

    def test_missing_columns(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "input.csv"
            output = Path(folder) / "output.json"
            source.write_text("Customer Id,Email\nC001,a@example.org\n")
            with self.assertRaises(ValueError):
                CustomerCleaner(source, output).clean()
            self.assertFalse(output.exists())

    def test_invalid_row_then_valid_row(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "input.csv"
            output = Path(folder) / "output.json"
            cleaner = CustomerCleaner(source, output)
            with open(source, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(cleaner.required_fields)
                writer.writerow(["C001", "Asha", "Rao", "invalid", "India", "2024-01-01"])
                writer.writerow(["C001", "Asha", "Rao", "a@example.org", "India", "2024-01-01"])
            with self.assertLogs(level="WARNING"):
                self.assertEqual(cleaner.clean(), (1, 1))


if __name__ == "__main__":
    unittest.main()
