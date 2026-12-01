import sqlite3
from pathlib import Path

# Project directory
ROOT = Path(__file__).resolve().parents[1]

# Database location
DB_PATH = ROOT / "data" / "payments.sqlite3"


def create_database():
    # Connect to SQLite
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    # Create payments table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS payments (
            transaction_id TEXT PRIMARY KEY,
            customer_id INTEGER,
            amount REAL
        )
    """)

    # Sample payment records
    payments = [
        ("TXN-101", 1, 500.00),
        ("TXN-102", 2, 200.00),
        ("TXN-103", 3, 750.00)
    ]

    # Insert sample records
    cursor.executemany("""
        INSERT OR IGNORE INTO payments
        (transaction_id, customer_id, amount)
        VALUES (?, ?, ?)
    """, payments)

    connection.commit()
    connection.close()

    print("SQLite database created successfully!")


if __name__ == "__main__":
    create_database()
