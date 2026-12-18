
import requests
import sqlite3

# Step 1: API URL
url = "https://openlibrary.org/search.json?q=python"

# Step 2: Fetch data from API
response = requests.get(url, timeout=20)
response.raise_for_status()

data = response.json()

# Step 3: Connect to SQLite database
connection = sqlite3.connect("books.db")
cursor = connection.cursor()

# Step 4: Create books table
cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    publication_year INTEGER
)
""")

# Step 5: Insert book records
books = data.get("docs", [])

for book in books[:20]:
    title = book.get("title", "Unknown")

    authors = book.get("author_name", [])
    author = authors[0] if authors else "Unknown"

    years = book.get("first_publish_year")
    year = years if isinstance(years, int) else None

    cursor.execute("""
    INSERT INTO books (title, author, publication_year)
    VALUES (?, ?, ?)
    """, (title, author, year))

# Step 6: Save changes
connection.commit()

# Step 7: Display records
cursor.execute("SELECT * FROM books")
records = cursor.fetchall()

print("\nBOOK RECORDS")
print("-" * 60)

for record in records:
    print(record)

print("\nTotal books stored:", len(records))

# Step 8: Close database connection
connection.close()
