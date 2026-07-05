import sqlite3

connection = sqlite3.connect("users.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")

username = input("Enter username: ")
password = input("Enter password: ")

try:
    cursor.execute(
        "INSERT INTO users(username, password) VALUES(?, ?)",
        (username, password)
    )

    connection.commit()
    print("User registered successfully!")

except sqlite3.IntegrityError:
    print("Username already exists!")

connection.close()