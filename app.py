
from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = "stock.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS stock (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sku TEXT NOT NULL,
            name TEXT NOT NULL,
            quantity INTEGER NOT NULL CHECK(quantity >= 0),
            reorder_level INTEGER NOT NULL,
            role TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


# CREATE - Add stock
@app.route("/stock", methods=["POST"])
def create_stock():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Valid JSON object required"}), 400

    required = ["sku", "name", "quantity", "reorder_level", "role"]

    if any(field not in data for field in required):
        return jsonify({"error": "Missing required fields"}), 400

    if not isinstance(data["quantity"], int) or isinstance(data["quantity"], bool) or data["quantity"] < 0:
        return jsonify({"error": "Quantity cannot be negative and must be an integer"}), 400

    if not isinstance(data["reorder_level"], int) or isinstance(data["reorder_level"], bool) or data["reorder_level"] < 0:
        return jsonify({"error": "Reorder level must be a non-negative integer"}), 400

    conn = get_db()
    cursor = conn.execute(
        "INSERT INTO stock (sku, name, quantity, reorder_level, role) VALUES (?, ?, ?, ?, ?)",
        (data["sku"], data["name"], data["quantity"],
         data["reorder_level"], data["role"])
    )
    conn.commit()
    stock_id = cursor.lastrowid
    conn.close()

    return jsonify({"message": "Stock created", "id": stock_id}), 201


# READ - View all stock
@app.route("/stock", methods=["GET"])
def get_stock():
    conn = get_db()
    records = conn.execute("SELECT * FROM stock").fetchall()
    conn.close()

    return jsonify([dict(row) for row in records]), 200


# UPDATE - Update stock
@app.route("/stock/<int:stock_id>", methods=["PUT"])
def update_stock(stock_id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Valid JSON object required"}), 400

    required = ["sku", "name", "quantity", "reorder_level", "role"]

    if any(field not in data for field in required):
        return jsonify({"error": "Missing required fields"}), 400

    if not isinstance(data["quantity"], int) or isinstance(data["quantity"], bool) or data["quantity"] < 0:
        return jsonify({"error": "Quantity cannot be negative"}), 400

    if not isinstance(data["reorder_level"], int) or isinstance(data["reorder_level"], bool) or data["reorder_level"] < 0:
        return jsonify({"error": "Invalid reorder level"}), 400

    conn = get_db()
    cursor = conn.execute(
        """UPDATE stock SET sku=?, name=?, quantity=?,
        reorder_level=?, role=? WHERE id=?""",
        (data["sku"], data["name"], data["quantity"],
         data["reorder_level"], data["role"], stock_id)
    )
    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Stock not found"}), 404

    return jsonify({"message": "Stock updated"}), 200


# DELETE - Delete stock
@app.route("/stock/<int:stock_id>", methods=["DELETE"])
def delete_stock(stock_id):
    conn = get_db()
    cursor = conn.execute("DELETE FROM stock WHERE id=?", (stock_id,))
    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Stock not found"}), 404

    return jsonify({"message": "Stock deleted"}), 200


if __name__ == "__main__":
    initialize_db()
    app.run(debug=True)
