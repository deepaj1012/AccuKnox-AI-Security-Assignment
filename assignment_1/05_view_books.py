
import sqlite3

# Connect to the existing database
connection = sqlite3.connect("books.db")
cursor = connection.cursor()

# Fetch all book records
cursor.execute("SELECT * FROM books")

records = cursor.fetchall()

# Display records
for book in records:
    print(book)

print("Total records:", len(records))

connection.close()
