# Product CSV Data Cleaner & SQLite Loader

A Python command-line tool that reads messy product CSV files, cleans and validates the data, stores valid records in an SQLite database, and exports invalid records into a separate CSV file.

## Features

- Reads product data from CSV files.
- Removes unnecessary spaces from data.
- Validates brand, model, and price.
- Rejects invalid product records.
- Detects and skips duplicate models.
- Stores valid products in an SQLite database.
- Exports rejected records to a separate CSV file.
- Maintains application logs using Python's logging module.
- Includes automated unit tests using Python's unittest module.

## Technologies Used

- Python 3
- CSV
- SQLite
- Argparse
- Logging
- Unittest

## Project Structure

```text
product_csv_loader/
│
├── loader.py
├── test_loader.py
├── phones.csv
├── README.md
├── devices.db
├── rejected.csv
└── loader.log
```

## How to Run

### 1. Run the Application

Open the terminal in the project folder and execute:

```bash
python loader.py --csv phones.csv
```

### 2. Run Automated Tests

Execute the following command:

```bash
python -m unittest test_loader.py
```

### 3. Optional Arguments

You can specify custom database and rejected CSV filenames:

```bash
python loader.py --csv phones.csv --db devices.db --rejected rejected.csv
```

## Output Files

| File | Description |
|---|---|
| devices.db | Stores valid and unique product records. |
| rejected.csv | Contains invalid product records. |
| loader.log | Records application activities and warnings. |

## Learning Outcomes

- Practiced Python file handling and CSV processing.
- Learned data cleaning and validation.
- Worked with SQLite database operations.
- Understood exception handling and duplicate detection.
- Learned basic application logging.
- Practiced writing automated unit tests.

