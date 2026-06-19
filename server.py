import socket
WAL_FILE = "wal.log"
store = {}

def handle_command(line, log=True):
    parts = line.split()
    if not parts:
        return "ERROR empty command"

    cmd = parts[0].upper()

    if cmd == "SET":
        if len(parts) < 3:
            return "ERROR usage: SET key value"
        key = parts[1]
        value = parts[2]
    if log:
        with open(WAL_FILE, "a") as f:
            f.write(line + "\n")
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
    if log:
        with open(WAL_FILE, "a") as f:
            f.write(line + "\n")
        if key in store:
            del store[key]
            return "OK"
        return "NOT_FOUND"

    else:
        return "ERROR unknown command"
def load_from_wal():
 try:
        with open(WAL_FILE, "r") as f:
            for line in f:
                handle_command(line.strip(), log=False) 
                print("rebuilt store from wal")
 except FileNotFoundError:
        print("no wal found, starting fresh")
load_from_wal()
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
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