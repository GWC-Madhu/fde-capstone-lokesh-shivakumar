import csv
import json
import logging
from datetime import date


class CustomerCleaner:
    def __init__(self, input_file, output_file):
        self.input_file = input_file
        self.output_file = output_file
        self.required_fields = (
            "Customer Id", "First Name", "Last Name",
            "Email", "Country", "Subscription Date",
        )

    def validate(self, row):
        # Check that each row has the expected number of columns.
        if None in row or None in row.values():
            raise ValueError("Wrong number of columns")

        # Clean whitespace and check required values.
        for field in self.required_fields:
            row[field] = row[field].strip()
            if not row[field]:
                raise ValueError(f"Missing {field}")

        # Check the basic email format.
        email = row["Email"]
        parts = email.split("@")
        if len(parts) != 2 or not parts[0] or "." not in parts[1]:
            raise ValueError("Invalid email")
        if any(char.isspace() for char in email):
            raise ValueError("Invalid email")
        if parts[1].startswith(".") or parts[1].endswith("."):
            raise ValueError("Invalid email")
        row["Email"] = parts[0] + "@" + parts[1].lower()

        # Check that the subscription date is a valid calendar date.
        try:
            if date.fromisoformat(row["Subscription Date"]).isoformat() != row["Subscription Date"]:
                raise ValueError
        except ValueError:
            raise ValueError("Invalid subscription date")

        return {field: row[field] for field in self.required_fields}

    def clean(self):
        valid_customers = []
        seen_ids = set()
        rejected = 0

        with open(self.input_file, "r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file, strict=True)
            if not reader.fieldnames or not all(
                field in reader.fieldnames for field in self.required_fields
            ):
                raise ValueError("Missing required CSV columns")
            if len(reader.fieldnames) != len(set(reader.fieldnames)):
                raise ValueError("Duplicate CSV columns")

            for row in reader:
                try:
                    customer = self.validate(row)
                    customer_id = customer["Customer Id"]
                    if customer_id in seen_ids:
                        raise ValueError("Duplicate customer ID")

                    seen_ids.add(customer_id)
                    valid_customers.append(customer)
                except ValueError as error:
                    rejected += 1
                    logging.warning("Line %s: %s", reader.line_num, error)

        with open(self.output_file, "w", encoding="utf-8") as file:
            json.dump(valid_customers, file, indent=4, ensure_ascii=False)

        return len(valid_customers), rejected


if __name__ == "__main__":
    logging.basicConfig(
        filename="errors.log", filemode="w", level=logging.WARNING,
        format="%(levelname)s - %(message)s",
    )
    cleaner = CustomerCleaner("customers.csv", "customers.json")
    try:
        accepted, rejected = cleaner.clean()
        print(f"Accepted: {accepted}")
        print(f"Rejected: {rejected}")
    except (OSError, ValueError, csv.Error) as error:
        logging.error("%s", error)
        print("Cleaning failed. Check errors.log.")
        raise SystemExit(1)
