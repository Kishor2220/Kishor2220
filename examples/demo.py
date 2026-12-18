"""Small ReturnIQ-360 example with synthetic data. Run with Python 3."""
import sqlite3
from pathlib import Path

QUERY = Path(__file__).with_name("eligible.sql").read_text(encoding="utf-8")


def simulate(db):
    with db:
        item = db.execute(QUERY).fetchone()
        if item is None:
            print("No eligible items left.")
            return
        order, number, pickup, inspection, repair, total = item
        db.execute("INSERT INTO return_cases VALUES (?, ?)", (order, number))
    print(f"Order #{order}, item {number}")
    print(f"Pickup {pickup} + inspection {inspection} + repair {repair} = R$ {total}")


def main():
    db = sqlite3.connect(":memory:")
    # All costs in this sample are whole Brazilian reais. Refunds are separate.
    db.executescript("""
        CREATE TABLE order_items (
            order_id INTEGER NOT NULL, item_id INTEGER NOT NULL,
            status TEXT NOT NULL, pickup INTEGER NOT NULL,
            inspection INTEGER NOT NULL, repair INTEGER NOT NULL,
            PRIMARY KEY (order_id, item_id)
        );
        CREATE TABLE return_cases (
            order_id INTEGER NOT NULL, item_id INTEGER NOT NULL,
            PRIMARY KEY (order_id, item_id)
        );
        INSERT INTO order_items VALUES
            (1042, 1, 'delivered', 10, 5, 0),
            (1042, 2, 'delivered', 15, 5, 10),
            (1043, 1, 'in transit', 10, 5, 5);
        INSERT INTO return_cases VALUES (1042, 1);
    """)
    simulate(db)
    simulate(db)  # The second pass skips the item we just recorded.
    db.close()


if __name__ == "__main__":
    main()
