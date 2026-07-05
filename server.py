import socket
import threading

HOST = "localhost"
PORT = 5000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
usernames = []

print("Server started...")

def broadcast(message):
    for client in clients:
        client.send(message)

def handle(client):
    while True:
        try:
            message = client.recv(1024)
            broadcast(message)
        except:
            index = clients.index(client)
            clients.remove(client)
            client.close()

            username = usernames[index]
            usernames.remove(username)

            broadcast(f"{username} left the chat.".encode())

            print(f"{username} disconnected.")

            break

while True:

    client, address = server.accept()

    print(f"Connected with {address}")

    client.send("USERNAME".encode())

    username = client.recv(1024).decode()

    usernames.append(username)
    clients.append(client)

    print(f"{username} joined the chat.")

    broadcast(f"{username} joined the chat!".encode())

    thread = threading.Thread(target=handle, args=(client,))
    thread.start()