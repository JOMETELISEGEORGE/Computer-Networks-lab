# Computer Networks Lab Programs (Python)

This repository contains Python implementations of various Computer Networks lab programs.

## Requirements

- Python 3.x
- No external libraries required (uses only built-in modules like `socket`, `random`, `time`, and `heapq`).

---

## Programs

### 1. prg2.py – HTTP Client
- Creates a TCP socket.
- Connects to a web server (Google).
- Sends an HTTP GET request.
- Receives and displays the webpage response.

Reference: :contentReference[oaicite:0]{index=0}

---

### 2. prg3.py – Stop-and-Wait ARQ Simulation
- Creates frames with sequence numbers and checksums.
- Simulates frame transmission.
- Randomly introduces transmission errors.
- Retransmits frames until successfully acknowledged.

Reference: :contentReference[oaicite:1]{index=1}

---

### 3. prg4.py – Sliding Window Protocol Simulation
- Simulates sender and receiver.
- Uses a fixed window size.
- Demonstrates frame loss and retransmission.
- Mimics Go-Back-N style communication.

Reference: :contentReference[oaicite:2]{index=2}

---

### 4. prg5.py – Framing Techniques
Implements:
- Character Count Framing
- Character Stuffing
- Character Unstuffing
- Bit Stuffing
- Bit Unstuffing

Reference: :contentReference[oaicite:3]{index=3}

---

### 5. prg6.py – Routing Algorithms
Implements:
- Static Routing
- RIP (Distance Vector Routing)
- OSPF (Shortest Path using Dijkstra's Algorithm)

Reference: :contentReference[oaicite:4]{index=4}

---

### 6. prg8server.py – Simple HTTP Server
- Listens on localhost (127.0.0.1:8080).
- Accepts HTTP GET requests.
- Returns "Hello World" for `/hello`.
- Returns 404 for invalid paths.

Reference: :contentReference[oaicite:5]{index=5}

---

### 7. prg8client.py – HTTP Client
- Connects to the HTTP server.
- Sends a GET request.
- Displays the server response.

Reference: :contentReference[oaicite:6]{index=6}

---

### 8. prg10.py – File Transfer Server Logic
- Simulates a TCP file server.
- Supports:
  - Upload
  - Download
- Stores uploaded files in memory using a dictionary.

Reference: :contentReference[oaicite:7]{index=7}

---

## How to Run

Run any program using:

```bash
python filename.py
```

Example:

```bash
python prg6.py
```

For the client-server program:

1. Start the server:
   ```bash
   python prg8server.py
   ```

2. Open another terminal and run:
   ```bash
   python prg8client.py
   ```

---

## Topics Covered

- Socket Programming
- HTTP Communication
- Stop-and-Wait ARQ
- Sliding Window Protocol
- Character & Bit Stuffing
- Routing Algorithms (Static, RIP, OSPF)
- Client-Server Communication
- Simple File Transfer

---

## Author

Computer Networks Laboratory Programs implemented in Python.
