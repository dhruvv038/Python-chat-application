import socket
import threading
import tkinter as tk
from tkinter import messagebox
import sqlite3
import hashlib
def open_chat_window():

    chat = tk.Toplevel()

    chat.title("Chat Room")

    chat.geometry("700x500")

    chat.resizable(False, False)

    heading = tk.Label(
        chat,
        text="Welcome to Chat Room",
        font=("Arial", 18, "bold")
    )

    heading.pack(pady=10)

    chat_box = tk.Text(
        chat,
        width=70,
        height=20,
        state="disabled"
    )

    chat_box.pack(pady=10)

    message_entry = tk.Entry(
        chat,
        width=55,
        font=("Arial", 12)
    )

    message_entry.pack(side="left", padx=10, pady=10)

    send_button = tk.Button(
    chat,
    text="Send",
    width=12,
    command = send_message
)
    

        
    

    send_button.pack(side="right", padx=10)
def login():

    username = username_entry.get().strip()
    password = password_entry.get()

    if username == "" or password == "":
        messagebox.showwarning(
            "Warning",
            "Please enter username and password."
        )
        return

    hashed_password = hashlib.sha256(
        password.encode()
    ).hexdigest()

    connection = sqlite3.connect("users.db")
    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT * FROM users
        WHERE username=? AND password=?
        """,
        (username, hashed_password)
    )

    user = cursor.fetchone()

    connection.close()

    if user:
        messagebox.showinfo(
            "succes",
        f"welcome {username}  !"
        ) 
        global client

        client= socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        client.connect(("127.0.0.1",5555))
        window.withdraw()
        open_chat_window()

        # Later we'll open the chat window here

    else:
        messagebox.showerror(
            "Error",
            "Invalid Username or Password"
        )
window = tk.Tk()

window.title("Chat Application")
window.geometry("400x300")
window.resizable(False, False)

# Title
title = tk.Label(window, text="Login", font=("Arial", 18, "bold"))
title.pack(pady=15)

# Username
username_label = tk.Label(window, text="Username")
username_label.pack()

username_entry = tk.Entry(window, width=30)
username_entry.pack(pady=5)

# Password
password_label = tk.Label(window, text="Password")
password_label.pack()

password_entry = tk.Entry(window, width=30, show="*")
password_entry.pack(pady=5)

# Login Button
login_button = tk.Button(
    window,
    text="Login",
    width=15,
    command=login
)

# Register Button
register_button = tk.Button(window, text="Register", width=15)
register_button.pack()

window.mainloop()