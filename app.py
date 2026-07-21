import sqlite3
from flask import Flask, request, jsonify

#initialize database and create table if it doesn't exist
def init_db():
    conn = sqlite3.connect('readings.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS readings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            temperature REAL NOT NULL
        )
    ''')
    conn.commit()
    conn.close()
app = Flask(__name__)

#in memory list to store sensor settings - DELETED since adding database functionality
# readings = []

# POST endpoint that accepts a JSON body with a "temperature" field, validates it, 
# and adds it to the sqlite3 reading table. 
# Return 400 if temperature is missing. 
@app.route("/readings", methods=["POST"])
def add_reading():
    data = request.get_json(silent=True)
    if not data or "temperature" not in data:
        return jsonify({"error": "Missing temperature field"}), 400
    temp = data["temperature"]
    if not isinstance(temp, (int, float)):
        return jsonify({"error": "Temperature must be a number"}), 400

    conn = sqlite3.connect('readings.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO readings (temperature) VALUES (?)", (temp,))
    conn.commit()
    conn.close()

    return jsonify({"message": "Reading added successfully"}), 201

# GET endpoint that returns all readings from the sqlite3 reading table in JSON format. 
@app.route("/readings", methods=["GET"])
def get_readings():
    conn = sqlite3.connect('readings.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM readings")
    rows = cursor.fetchall()
    conn.close()

    readings = [{"id": row[0], "temperature": row[1]} for row in rows]
    return jsonify(readings), 200 #200 standard ok status


init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)