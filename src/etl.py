"""Simple CSV-to-MySQL ETL for customer support ticket analytics."""

import csv
import os
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

import mysql.connector
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = ROOT / "data" / "support_tickets.csv"
load_dotenv(ROOT / ".env")

DATE_FORMAT = "%Y-%m-%d %H:%M:%S"
VALID_PRIORITIES = {"Low", "Medium", "High", "Urgent"}
VALID_STATUSES = {"Open", "In Progress", "Resolved"}


def parse_datetime(value):
    """Convert a CSV date string to a Python datetime; blank means no date."""
    if not value or not value.strip():
        return None
    return datetime.strptime(value.strip(), DATE_FORMAT)


def transform_row(row):
    """Validate and transform one CSV record."""
    ticket_id = int(row["ticket_id"])
    customer_id = int(row["customer_id"])
    created_at = parse_datetime(row["created_at"])
    resolved_at = parse_datetime(row["resolved_at"])
    category = row["category"].strip()
    priority = row["priority"].strip()
    status = row["status"].strip()
    channel = row["channel"].strip()
    segment = row["customer_segment"].strip()

    if not category or not channel or not segment:
        raise ValueError("category, channel and customer_segment are required")
    if priority not in VALID_PRIORITIES:
        raise ValueError(f"invalid priority: {priority}")
    if status not in VALID_STATUSES:
        raise ValueError(f"invalid status: {status}")
    if created_at is None:
        raise ValueError("created_at is required")
    if status == "Resolved" and resolved_at is None:
        raise ValueError("resolved ticket must have resolved_at")
    if status != "Resolved" and resolved_at is not None:
        raise ValueError("unresolved ticket must not have resolved_at")
    if resolved_at and resolved_at < created_at:
        raise ValueError("resolved_at cannot be earlier than created_at")

    resolution_hours = None
    if resolved_at:
        seconds = Decimal(str((resolved_at - created_at).total_seconds()))
        resolution_hours = (seconds / Decimal("3600")).quantize(Decimal("0.01"))

    return {
        "ticket_id": ticket_id,
        "customer_id": customer_id,
        "customer_segment": segment,
        "created_at": created_at,
        "resolved_at": resolved_at,
        "category": category,
        "priority": priority,
        "status": status,
        "channel": channel,
        "resolution_hours": resolution_hours,
    }


def connect_database():
    """Connect using environment variables; credentials stay outside source code."""
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "3306")),
        database=os.getenv("DB_NAME", "support_analytics"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD", ""),
    )


def main():
    if not DATA_FILE.exists():
        raise FileNotFoundError(f"Sample CSV not found: {DATA_FILE}")

    connection = connect_database()
    cursor = connection.cursor()

    customer_sql = """
        INSERT INTO customers (customer_id, customer_segment)
        VALUES (%s, %s)
        ON DUPLICATE KEY UPDATE customer_segment = VALUES(customer_segment)
    """
    ticket_sql = """
        INSERT INTO support_tickets
        (ticket_id, customer_id, created_at, resolved_at, category,
         priority, status, channel, resolution_hours)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
            customer_id = VALUES(customer_id),
            created_at = VALUES(created_at),
            resolved_at = VALUES(resolved_at),
            category = VALUES(category),
            priority = VALUES(priority),
            status = VALUES(status),
            channel = VALUES(channel),
            resolution_hours = VALUES(resolution_hours)
    """

    loaded = 0
    rejected = 0
    try:
        with DATA_FILE.open("r", newline="", encoding="utf-8") as csv_file:
            reader = csv.DictReader(csv_file)
            for line_number, row in enumerate(reader, start=2):
                try:
                    record = transform_row(row)
                    cursor.execute(
                        customer_sql,
                        (record["customer_id"], record["customer_segment"]),
                    )
                    cursor.execute(
                        ticket_sql,
                        (
                            record["ticket_id"],
                            record["customer_id"],
                            record["created_at"],
                            record["resolved_at"],
                            record["category"],
                            record["priority"],
                            record["status"],
                            record["channel"],
                            record["resolution_hours"],
                        ),
                    )
                    loaded += 1
                except (ValueError, KeyError, TypeError, InvalidOperation) as error:
                    rejected += 1
                    print(f"Skipped CSV line {line_number}: {error}")

        connection.commit()
        print(f"ETL completed. Loaded/updated: {loaded}; rejected: {rejected}.")
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    main()
