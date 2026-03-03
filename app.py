from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

# Create DB connection
def get_db():
    return sqlite3.connect("buspass.db")

# Create table if not exists
def create_table():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bus_pass (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            route TEXT,
            pass_type TEXT,
            status TEXT
        )
    """)
    conn.commit()
    conn.close()

# Call table creation
create_table()

@app.route("/apply", methods=["POST"])
def apply_pass():
    data = request.json
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO bus_pass (name, email, route, pass_type, status)
        VALUES (?, ?, ?, ?, ?)
    """, (data["name"], data["email"], data["route"], data["pass_type"], "Pending"))

    conn.commit()
    conn.close()

    return jsonify({"message": "Bus pass applied successfully!"})

@app.route("/passes", methods=["GET"])
def view_passes():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM bus_pass")
    rows = cursor.fetchall()
    conn.close()
    return jsonify(rows)

if __name__ == "__main__":
    app.run(debug=True)
