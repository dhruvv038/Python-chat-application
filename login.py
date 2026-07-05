import sqlite3

connection = sqlite3.connect("users.db")
cursor = connection.cursor()

username = input("Username: ")
password = input("Password: ")

cursor.execute(
    "SELECT * FROM users WHERE username=? AND password=?",
    (username, password)
)

user = cursor.fetchone()

if user:
    print("Login Successful!")
else:
    print("Invalid Username or Password!")

connection.close()