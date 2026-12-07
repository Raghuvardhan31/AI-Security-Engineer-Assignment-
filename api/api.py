
from flask import Flask, jsonify

app = Flask(__name__)

# Student data
students = [
    {"name": "Rahul", "score": 85},
    {"name": "Priya", "score": 90},
    {"name": "Arun", "score": 75},
    {"name": "Sneha", "score": 95},
    {"name": "Kiran", "score": 80}
]

# Your own book data
books = [
    {
        "title": "Python Basics",
        "author": "John Smith",
        "publication_year": 2020
    },
    {
        "title": "Learning SQL",
        "author": "David Miller",
        "publication_year": 2021
    },
    {
        "title": "Clean Code",
        "author": "Robert Martin",
        "publication_year": 2008
    },
    {
        "title": "Data Science",
        "author": "James Wilson",
        "publication_year": 2022
    },
    {
        "title": "Artificial Intelligence",
        "author": "Andrew Ng",
        "publication_year": 2023
    }
]


# Students API
@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)


# Books API
@app.route("/books", methods=["GET"])
def get_books():
    return jsonify(books)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
