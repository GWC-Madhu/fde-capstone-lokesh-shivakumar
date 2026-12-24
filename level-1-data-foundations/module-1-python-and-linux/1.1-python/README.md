# Customer CSV-to-JSON Cleaner

A Python application that reads customer records from a CSV file, validates and cleans them, writes valid records to JSON, and logs invalid records with their line numbers and rejection reasons.

## Project files

| File | Purpose |
|---|---|
| cleaner.py | CustomerCleaner class and application entry point |
| customers.csv | Ten synthetic customer records with valid and invalid values |
| test_cleaner.py | Automated tests |
| results/ | Sample JSON output and error log |

## Execution

Requires Python 3.10 or later. No external packages or API credentials are needed.

```bash
python cleaner.py
```

The program reads customers.csv and writes customers.json and errors.log in the current directory. Each execution replaces the generated output and log.

## Validation

- Required customer ID, first name, last name, email, country and subscription date
- Consistent CSV headers and row column counts
- Basic email format and valid calendar dates
- Duplicate customer IDs (first valid record is retained)
- Whitespace removal and lowercase email domains

## Python concepts

| Concept | Implementation |
|---|---|
| OOP | CustomerCleaner class, object, constructor, instance attributes and methods |
| File handling | Reading CSV and writing JSON with context managers |
| Exceptions | ValueError and try/except for invalid records and file errors |
| Data structures | List of accepted customers, dictionary per record, set of IDs, tuple of required fields |
| Memory basics | Reads CSV line by line and stores accepted records and IDs in memory |
| Error logging | Python logging records line numbers and validation errors |

## Sample results

| Input | Accepted | Rejected |
|---:|---:|---:|
| 10 | 5 | 5 |

The [JSON output](results/customers.json) and [error log](results/errors.log) show the result of the sample execution.

## Tests

```bash
python -m unittest -v
```

## Data source

The bundled CSV contains synthetic records for reproducible validation. The application was also tested on the original [public customer dataset](https://github.com/AhlanAlghiff/dataset/blob/master/customers-1000.csv). All 1,000 records passed the implemented rules. Additional source columns are excluded from the output.

Email validation checks basic formatting only. This implementation keeps accepted records in memory and is intended for small to moderate CSV files.
