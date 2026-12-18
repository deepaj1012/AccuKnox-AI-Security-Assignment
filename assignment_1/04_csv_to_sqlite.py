
import csv
import sqlite3

# Step 1: Connect to SQLite database
connection = sqlite3.connect("users.db")
cursor = connection.cursor()

# Step 2: Create users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
)
""")

# Step 3: Open CSV file
with open("assignment_1/users.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    # Step 4: Read and insert CSV records
    for row in reader:
        try:
            cursor.execute(
                "INSERT INTO users (name, email) VALUES (?, ?)",
                (row["name"], row["email"])
            )
        except sqlite3.IntegrityError:
            print("Duplicate email skipped:", row["email"])

# Step 5: Save changes
connection.commit()

# Step 6: Display stored records
cursor.execute("SELECT * FROM users")
records = cursor.fetchall()

print("\nUSER RECORDS")
print("-" * 40)

for record in records:
    print(record)

print("\nTotal users stored:", len(records))

# Step 7: Close database
connection.close()
