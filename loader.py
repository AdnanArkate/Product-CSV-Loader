import argparse
import csv
import sqlite3
import logging


# Setting up logging
logging.basicConfig(
    filename="loader.log",
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)


def clean_and_validate(row):
    brand = (row.get("brand") or "").strip()
    model = (row.get("model") or "").strip()
    price = (row.get("price") or "").strip()

    try:
        price = float(price)
    except ValueError:
        logging.warning("Invalid price found.")
        return None

    if not brand or not model or price <= 0:
        logging.warning("Invalid product row found.")
        return None

    return brand, model, price


def load_products(csv_path, db_path, rejected_path):

    inserted = 0
    skipped = 0
    rejected = []

    # Connect to database
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    # Create table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS devices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            brand TEXT NOT NULL,
            model TEXT NOT NULL UNIQUE,
            price REAL NOT NULL
        )
    """)

    # Read CSV file
    with open(csv_path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:

            product = clean_and_validate(row)

            if product is None:
                rejected.append(row)
                continue

            brand, model, price = product

            cursor.execute("""
                INSERT OR IGNORE INTO devices (brand, model, price)
                VALUES (?, ?, ?)
            """, (brand, model, price))

            if cursor.rowcount == 1:
                inserted += 1
                logging.info(f"Inserted product: {model}")

            else:
                skipped += 1
                logging.warning(f"Duplicate model skipped: {model}")

    connection.commit()
    connection.close()

    # Save rejected rows
    if rejected:
        with open(rejected_path, "w", encoding="utf-8", newline="") as file:

            writer = csv.DictWriter(
                file,
                fieldnames=rejected[0].keys()
            )

            writer.writeheader()
            writer.writerows(rejected)

    logging.info("CSV processing completed.")

    print(
        f"Inserted: {inserted} | "
        f"Skipped duplicates: {skipped} | "
        f"Rejected: {len(rejected)}"
    )

    return inserted, skipped, len(rejected)


def main():

    parser = argparse.ArgumentParser(
        description="Clean CSV product data and store it in SQLite."
    )

    parser.add_argument("--csv", required=True, help="Input CSV file")
    parser.add_argument("--db", default="devices.db", help="Database file")
    parser.add_argument("--rejected", default="rejected.csv",
                        help="Rejected rows file")

    args = parser.parse_args()

    load_products(args.csv, args.db, args.rejected)


if __name__ == "__main__":
    main()