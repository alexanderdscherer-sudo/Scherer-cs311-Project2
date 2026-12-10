# Project 2: USI Pathfinder - starter.
#
# Complete Graph, dijkstra, and campus_route below. See
# Project 2 USI Pathfinder.pdf for the assignment requirements.

import heapq
from typing import Tuple

Node = str
Edge = Tuple[Node, Node, float]


class Graph:
    # Weighted, undirected graph as an adjacency list.

    def __init__(self):
        self.adjacency = {}
        # Keep closed pairs separate so reopening an edge restores access
        # without rebuilding the adjacency list.
        self.closed_edges = set()

    def add_node(self, node):
        if node not in self.adjacency:
            self.adjacency[node] = []

    def add_edge(self, a, b, weight):
        # Add an undirected edge in both directions.
        if weight < 0:
            raise ValueError("Edge weight must be nonnegative")
        self.add_node(a)
        self.add_node(b)
        self.adjacency[a].append((b, weight))
        self.adjacency[b].append((a, weight))

    def close_edge(self, a, b):
        # Mark the edge between a and b as closed (does not remove it from adjacency).
        self.closed_edges.add((a, b))
        self.closed_edges.add((b, a))

    def reopen_edge(self, a, b):
        # Reopen the connection between a and b.
        self.closed_edges.discard((a, b))
        self.closed_edges.discard((b, a))

    def neighbors(self, node):
        # Return (neighbor, weight) pairs for edges that are currently open.
        return [(neighbor, weight) for neighbor, weight in self.adjacency.get(node, [])
                if (node, neighbor) not in self.closed_edges]


def dijkstra(graph, start, end):
    # Dijkstra's algorithm using a min-priority queue (heapq). Return
    # (total_travel_time, ordered_path) or None if `end` is unreachable
    # from `start`. Must skip stale priority-queue entries - a popped
    # distance that no longer matches the current best-known distance
    # for that node.
    if start not in graph.adjacency or end not in graph.adjacency:
        return None
    if start == end:
        return (0, [start])

    distances = {node: float('inf') for node in graph.adjacency}
    parents = {start: None}
    distances[start] = 0
    pq = [(0, start)]

    while pq:
        current_distance, current_node = heapq.heappop(pq)
        if current_distance > distances[current_node]:
            continue
        if current_node == end:
            path = []
            node = end
            while node is not None:
                path.append(node)
                node = parents[node]
            path.reverse()
            return current_distance, path

        for neighbor, weight in graph.neighbors(current_node):
            new_distance = current_distance + weight
            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                parents[neighbor] = current_node
                heapq.heappush(pq, (new_distance, neighbor))

    return None


def campus_route(map_graph, src, dest):
    # Primary entry point tying the graph and Dijkstra together. Given
    # the current state of `map_graph` (including any active closures),
    # return the shortest route from `src` to `dest`.
    return dijkstra(map_graph, src, dest)