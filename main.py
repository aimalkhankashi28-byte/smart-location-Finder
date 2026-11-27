[8:38 AM, 11/27/2026] +92 371 5909850: from flask import Flask, request, jsonify, render_template_string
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
    <h2…
[8:55 AM, 11/27/2026] +92 371 5909850: import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import webbrowser

DB_NAME = "locations.db"

def get_locations():
    with sqlite3.connect(DB_NAME) as conn:
        return conn.execute("""
            SELECT id, request_id, latitude, longitude, shared_at
            FROM locations
            ORDER BY id DESC
        """).fetchall()

def refresh_data():
    for item in table.get_children():
        table.delete(item)

    try:
        for record in get_locations():
            table.insert("", "end", values=record)
    except sqlite3.Error as error:
        messagebox.showerror("Database Error", str(error))

def open_map():
    selected = table.selection()
    if not selected:
        messagebox.showinfo("Select", "Please select a location.")
        return

    values = table.item(selected[0], "values")
    latitude = values[2]
    longitude = values[3]

    url = f"https://www.google.com/maps?q={latitude},{longitude}"
    webbrowser.open(url)

root = tk.Tk()
root.title("Smart Location Finder")
root.geometry("850x500")

heading = tk.Label(
    root,
    text="Smart Location Finder Dashboard",
    font=("Arial", 20, "bold")
)
heading.pack(pady=15)

columns = ("ID", "Request ID", "Latitude", "Longitude", "Shared At")

table = ttk.Treeview(root, columns=columns, show="headings")

for column in columns:
    table.heading(column, text=column)
    table.column(column, width=150)

table.pack(fill="both", expand=True, padx=15, pady=10)

buttons = tk.Frame(root)
buttons.pack(pady=10)

tk.Button(
    buttons,
    text="Refresh Locations",
    command=refresh_data
).pack(side="left", padx=10)

tk.Button(
    buttons,
    text="Open Selected Location on Map",
    command=open_map
).pack(side="left", padx=10)

refresh_data()

root.mainloop()
