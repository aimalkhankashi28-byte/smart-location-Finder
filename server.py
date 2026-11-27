from flask import Flask, request, jsonify, render_template_string
import sqlite3
import os
from datetime import datetime

app = Flask(_name_)

DB = "location_data.db"

def setup_database():
    with sqlite3.connect(DB) as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS locations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            request_id TEXT NOT NULL,
            latitude REAL NOT NULL,
            longitude REAL NOT NULL,
            shared_at TEXT NOT NULL
        )
        """)

setup_database()

PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Location Sharing</title>
    <meta name="viewport" content="width=device-width, initial-scale=1">
</head>
<body style="font-family:Arial;text-align:center;padding:30px">
    <h2>Smart Location Finder</h2>
    <p>آپ سے اپنی موجودہ لوکیشن شیئر کرنے کی اجازت مانگی جا رہی ہے۔</p>
    <p>صرف اپنی مرضی سے اجازت دیں۔</p>
    <button onclick="shareLocation()">Share My Location</button>
    <p id="result"></p>

<script>
async function shareLocation() {
    if (!navigator.geolocation) {
        document.getElementById("result").innerText =
            "Location is not supported.";
        return;
    }

    navigator.geolocation.getCurrentPosition(async function(pos) {
        const response = await fetch("/share", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({
                request_id: new URLSearchParams(location.search).get("id"),
                latitude: pos.coords.latitude,
                longitude: pos.coords.longitude
            })
        });

        document.getElementById("result").innerText =
            response.ok ? "Location shared successfully." :
            "Request invalid or expired.";
    }, function() {
        document.getElementById("result").innerText =
            "Location permission was not granted.";
    });
}
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return "Smart Location Finder Server is running."

@app.route("/share-location")
def share_page():
    request_id = request.args.get("id", "")
    if not request_id:
        return "Invalid sharing link.", 400
    return render_template_string(PAGE)

@app.route("/share", methods=["POST"])
def save_location():
    data = request.get_json(silent=True) or {}

    request_id = data.get("request_id")
    lat = data.get("latitude")
    lon = data.get("longitude")

    if not request_id or lat is None or lon is None:
        return jsonify({"error": "Invalid data"}), 400

    try:
        lat, lon = float(lat), float(lon)
        if not (-90 <= lat <= 90 and -180 <= lon <= 180):
            raise ValueError()
    except (ValueError, TypeError):
        return jsonify({"error": "Invalid coordinates"}), 400

    with sqlite3.connect(DB) as conn:
        conn.execute("""
        INSERT INTO locations
        (request_id, latitude, longitude, shared_at)
        VALUES (?, ?, ?, ?)
        """, (
            request_id, lat, lon,
            datetime.utcnow().isoformat()
        ))

    return jsonify({"message": "Location saved"})

if _name_ == "_main_":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
