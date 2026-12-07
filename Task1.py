
import requests
import sqlite3

url = "http://127.0.0.1:5000/books"

response = requests.get(url)
response.raise_for_status()

data = response.json()

connection = sqlite3.connect("books.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    publication_year INTEGER
)
""")

for book in data:
    title = book.get("title", "Unknown")
    author = book.get("author", "Unknown")
    year = book.get("publication_year")

    cursor.execute("""
    INSERT INTO books (title, author, publication_year)
    VALUES (?, ?, ?)
    """, (title, author, year))

connection.commit()

cursor.execute("SELECT * FROM books")
books = cursor.fetchall()

for book in books:
    print(book)

connection.close()
