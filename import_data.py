
import csv
import sqlite3

conn = sqlite3.connect("stock.db")

with open("practice-data.csv", "r", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for row in reader:
        quantity = int(row["quantity"])
        reorder_level = int(row["reorder_level"])

        if quantity < 0 or reorder_level < 0:
            print("Invalid stock:", row)
            continue

        conn.execute(
            """INSERT INTO stock
            (sku, name, quantity, reorder_level, role)
            VALUES (?, ?, ?, ?, ?)""",
            (
                row["sku"],
                row["name"],
                quantity,
                reorder_level,
                row["role"]
            )
        )

conn.commit()
conn.close()

print("Practice data imported successfully!")
