import socket

store = {}

def handle_command(line):
    parts = line.split()
    if not parts:
        return "ERROR empty command"

    cmd = parts[0].upper()

    if cmd == "SET":
        if len(parts) < 3:
            return "ERROR usage: SET key value"
        key = parts[1]
        value = parts[2]
        store[key] = value
        return "OK"

    elif cmd == "GET":
        if len(parts) < 2:
            return "ERROR usage: GET key"
        key = parts[1]
        return store.get(key, "NOT_FOUND")

    elif cmd == "DEL":
        if len(parts) < 2:
            return "ERROR usage: DEL key"
        key = parts[1]
        if key in store:
            del store[key]
            return "OK"
        return "NOT_FOUND"

    else:
        return "ERROR unknown command"

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 6380))
server.listen()
print("server listening on port 6380")

conn, addr = server.accept()
print("a client connected!")

while True:
    data = conn.recv(1024)
    if not data:
        break
    line = data.decode().strip()
    response = handle_command(line)
    conn.sendall((response + "\n").encode())

conn.close()