"""
Project 2: USI Pathfinder -- starter.

Complete Graph, dijkstra, and campus_route below. See
Project 2 USI Pathfinder.pdf for the assignment requirements.
"""

import heapq
from typing import Dict, List, Optional, Set, Tuple

Node = str
Edge = Tuple[Node, Node, float]


class Graph:
    """Weighted, undirected graph as an adjacency list."""

    def __init__(self) -> None:
        self.adjacency: Dict[Node, List[Tuple[Node, float]]] = {}
        # Keep closed pairs separate so reopening an edge restores access
        # without rebuilding the adjacency list.
        self.closed_edges: Set[frozenset] = set()

    def add_node(self, node: Node) -> None:
        self.adjacency.setdefault(node, [])

    def add_edge(self, a: Node, b: Node, weight: float) -> None:
        """Add an undirected edge in both directions."""
        if weight < 0:
            raise ValueError("Edge weights cannot be negative.")

        self.add_node(a)
        self.add_node(b)

        self.adjacency[a] = [
            (neighbor, w) for neighbor, w in self.adjacency[a]
            if neighbor != b
        ]
        self.adjacency[b] = [
            (neighbor, w) for neighbor, w in self.adjacency[b]
            if neighbor != a
        ]

        self.adjacency[a].append((b, weight))
        self.adjacency[b].append((a, weight))

    def close_edge(self, a: Node, b: Node) -> None:
        """Mark the edge between a and b as closed (does not remove it from adjacency)."""
        self.closed_edges.add(frozenset((a, b)))

    def reopen_edge(self, a: Node, b: Node) -> None:
        """Reopen the connection between a and b."""
        self.closed_edges.discard(frozenset((a, b)))

    def neighbors(self, node: Node) -> List[Tuple[Node, float]]:
        """Return (neighbor, weight) pairs for edges that are currently open."""
        return [
            (neighbor, weight)
            for neighbor, weight in self.adjacency.get(node, [])
            if frozenset((node, neighbor)) not in self.closed_edges
        ]


def dijkstra(graph: Graph, start: Node, end: Node) -> Optional[Tuple[float, List[Node]]]:
    """
    Dijkstra's algorithm using a min-priority queue (heapq). Return
    (total_travel_time, ordered_path) or None if `end` is unreachable
    from `start`. Must skip stale priority-queue entries -- a popped
    distance that no longer matches the current best-known distance
    for that node.
    """
    if start not in graph.adjacency or end not in graph.adjacency:
        return None

    distances = {start: 0}
    previous = {}
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance != distances[current_node]:
            continue

        if current_node == end:
            break

        for neighbor, weight in graph.neighbors(current_node):
            new_distance = current_distance + weight

            if neighbor not in distances or new_distance < distances[neighbor]:
                distances[neighbor] = new_distance
                previous[neighbor] = current_node
                heapq.heappush(
                    priority_queue,
                    (new_distance, neighbor)
                )

    if end not in distances:
        return None

    path = []
    current_node = end

    while current_node != start:
        path.append(current_node)
        current_node = previous[current_node]

    path.append(start)
    path.reverse()

    return distances[end], path

def campus_route(map_graph: Graph, src: Node, dest: Node) -> Optional[Tuple[float, List[Node]]]:
    """
    Primary entry point tying the graph and Dijkstra together. Given
    the current state of `map_graph` (including any active closures),
    return the shortest route from `src` to `dest`.
    """
    return dijkstra(map_graph, src, dest)
