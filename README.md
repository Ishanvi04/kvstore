# kvstore
A key-value store I built from scratch in Python to learn how databases 
work under the hood — how they handle networking, store data, and respond 
to commands.

## Features

- TCP server that accepts client connections
- Text protocol with `SET`, `GET`, and `DEL` commands
- In-memory key-value storage

## How to run

Start the server:

```bash
python3 server.py
```

Then connect from another terminal and send commands:

```bash
nc localhost 6380
SET name ishanvi
GET name
```

## Roadmap

- Persistence with a write-ahead log
- Handling multiple clients at once
- Leader–follower replication
- Raft consensus for fault tolerance

## Built with

Python, sockets

