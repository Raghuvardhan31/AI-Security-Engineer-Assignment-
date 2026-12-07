
import csv
import sqlite3

connection = sqlite3.connect("users.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE
)
""")

with open("users.csv", "r", newline="") as file:

    reader = csv.DictReader(file)

    for row in reader:

        cursor.execute("""
        INSERT OR IGNORE INTO users (name, email)
        VALUES (?, ?)
        """, (row["name"], row["email"]))

connection.commit()

cursor.execute("SELECT * FROM users")

users = cursor.fetchall()

for user in users:
    print(user)

connection.close()
