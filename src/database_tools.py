import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DB_PATH = ROOT / "data" / "payments.sqlite3"


def check_transaction_id(transaction_id):
    """Check whether a payment transaction exists."""

    # Open database in read-only mode
    with sqlite3.connect(
        f"file:{DB_PATH}?mode=ro",
        uri=True
    ) as connection:

        cursor = connection.cursor()

        # Use a parameterized SQL query
        cursor.execute(
            """
            SELECT transaction_id, customer_id, amount
            FROM payments
            WHERE transaction_id = ?
            """,
            (transaction_id,)
        )

        result = cursor.fetchone()

    if result:
        return {
            "found": True,
            "transaction_id": result[0],
            "customer_id": result[1],
            "amount": result[2]
        }

    return {
        "found": False,
        "transaction_id": transaction_id
    }


if __name__ == "__main__":
    print(check_transaction_id("TXN-101"))
