import sqlite3
from flask import Flask, request, jsonify
app = Flask(__name__)

#initialize database and create table if it doesn't exist
def init_db():
    conn = sqlite3.connect('readings.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS bus_updates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            trip_id TEXT,
            route_id TEXT,
            stop_id TEXT,
            delay INTEGER
        )
    ''')
    conn.commit()
    conn.close()

# POST endpoint that accepts a JSON body with a trip_id, route_id, stop_id, dela field, validates it, 
# and adds it to the sqlite3 bus_updates table. 
# Return 400 if any field is missing. 
@app.route("/bus_updates", methods=["POST"])
def add_bus_update():
    data = request.get_json(silent=True)
    if not data or "trip_id" not in data or "route_id" not in data or "stop_id" not in data or "delay" not in data:
        return jsonify({"error": "Missing required fields"}), 400

    trip_id = data["trip_id"]
    route_id = data["route_id"]
    stop_id = data["stop_id"]
    delay = data["delay"]

    conn = sqlite3.connect('readings.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO bus_updates (trip_id, route_id, stop_id, delay) VALUES (?, ?, ?, ?)",
                   (trip_id, route_id, stop_id, delay))
    conn.commit()
    conn.close()

    return jsonify({"message": "Bus update added successfully"}), 201

@app.route("/bus_updates", methods=["GET"])
def get_bus_updates():
    conn = sqlite3.connect('readings.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM bus_updates")
    rows = cursor.fetchall()
    conn.close()

    bus_updates = [{"id": row[0], "trip_id": row[1], "route_id": row[2], "stop_id": row[3], "delay": row[4]} for row in rows]
    return jsonify(bus_updates), 200




init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)