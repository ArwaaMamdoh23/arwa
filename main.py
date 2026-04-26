import threading
import time
import random
from enum import Enum
from collections import defaultdict

class State(Enum):
    FOLLOWER = 1
    CANDIDATE = 2
    LEADER = 3

class RaftNode:
    def __init__(self, node_id, peers):
        self.node_id = node_id
        self.peers = peers
        self.state = State.FOLLOWER
        self.current_term = 0
        self.voted_for = None
        self.log = []
        self.commit_index = 0
        self.last_applied = 0
        self.next_index = defaultdict(lambda: 0)
        self.match_index = defaultdict(lambda: 0)
        self.election_timeout = random.uniform(150, 300) / 1000
        self.heartbeat_interval = 0.05
        self.lock = threading.Lock()
        self.reset_election_timer()

    def reset_election_timer(self):
        self.election_timer = time.time() + self.election_timeout

    def start_election(self):
        with self.lock:
            self.state = State.CANDIDATE
            self.current_term += 1
            self.voted_for = self.node_id
            self.reset_election_timer()
            votes = 1
            for peer in self.peers:
                if self.request_vote(peer):
                    votes += 1
            if votes > len(self.peers) // 2:
                self.state = State.LEADER
                self.next_index = {peer: len(self.log) for peer in self.peers}
                self.match_index = {peer: 0 for peer in self.peers}
                self.send_heartbeats()

    def request_vote(self, peer):
        # Simulate sending a RequestVote RPC to a peer
        return random.choice([True, False])

    def send_heartbeats(self):
        while self.state == State.LEADER:
            for peer in self.peers:
                self.append_entries(peer)
            time.sleep(self.heartbeat_interval)

    def append_entries(self, peer):
        # Simulate sending an AppendEntries RPC to a peer
        pass

    def run(self):
        while True:
            with self.lock:
                if self.state == State.FOLLOWER and time.time() > self.election_timer:
                    self.start_election()
                elif self.state == State.CANDIDATE and time.time() > self.election_timer:
                    self.start_election()
                elif self.state == State.LEADER:
                    self.send_heartbeats()
            time.sleep(0.01)

class KeyValueStore:
    def __init__(self, raft_node):
        self.raft_node = raft_node
        self.store = {}

    def put(self, key, value):
        if self.raft_node.state == State.LEADER:
            self.raft_node.log.append((key, value))
            self.raft_node.commit_index += 1
            self.apply_log()
        else:
            print("Not the leader. Redirecting to leader...")

    def get(self, key):
        return self.store.get(key, None)

    def apply_log(self):
        while self.raft_node.last_applied < self.raft_node.commit_index:
            self.raft_node.last_applied += 1
            key, value = self.raft_node.log[self.raft_node.last_applied - 1]
            self.store[key] = value

node_ids = [1, 2, 3, 4, 5]
nodes = [RaftNode(node_id, [peer for peer in node_ids if peer != node_id]) for node_id in node_ids]

threads = [threading.Thread(target=node.run) for node in nodes]
for thread in threads:
    thread.start()

kv_stores = [KeyValueStore(node) for node in nodes]

leader_store = kv_stores[0]  # Assuming the first node is the leader
leader_store.put("key1", "value1")
print(leader_store.get("key1"))
