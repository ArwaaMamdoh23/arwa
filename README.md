# Raft Consensus Simulation (Educational Prototype)

## Overview
This project is a simplified educational simulation of the Raft consensus algorithm implemented in Python. It demonstrates core distributed systems concepts such as leader election, state transitions, and a basic replicated key-value store built on top of a log structure.

Note: This is not a production-ready Raft implementation. It is designed for learning purposes only and simplifies several critical aspects of the real Raft protocol.

---

## Features

- Node states: Follower, Candidate, Leader  
- Simulated leader election process  
- Basic heartbeat mechanism (thread-based)  
- Simplified log replication concept  
- In-memory key-value store built on top of the log  
- Multi-threaded node execution  

---

## Architecture

- RaftNode: Represents a node in the cluster  
- KeyValueStore: Simple state machine using Raft log  
- Cluster: Simulated via list of peer nodes  

Each node runs in its own thread and handles:
- Election timeout
- State transitions
- Leader heartbeat loop

---

## Limitations

- Voting is randomly simulated  
- No real networking or RPC  
- No persistent storage  
- No real log replication  
- No safety guarantees  
- Leader selection is not fully consistent  

---

## How It Works

1. Nodes start as followers  
2. Election timeout triggers candidate state  
3. Candidate requests votes (randomized)  
4. Majority vote → becomes leader  
5. Leader sends heartbeats  
6. Writes are stored in leader log and applied locally  

---

## How to Run

```bash
python main.py
