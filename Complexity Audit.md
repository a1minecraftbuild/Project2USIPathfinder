
# Complexity Audit
## Graph Representation
My program uses an adjacency list to store the campus graph. An adjacency list was chosen because the campus has only a few connections compared to the number of possible connections between buildings. It also makes it easy to access a building's neighbors without checking every possible connection. Each edge is stored in both directions because the graph is undirected.

A min-heap is used in Dijkstra's algorithm to quickly select the next waypoint with the lowest known travel time. This is faster than searching through every waypoint to find the smallest distance. The heap also allows the algorithm to skip outdated entries when a shorter route has already been found.

## Big O Complexity
V represents the number of vertices or campus waypoints, and E represents the number of edges or campus connections.
- Graph Storage: O(V + E)
  The adjacency list stores every waypoint and its connections. Since each undirected edge is stored twice, the total storage still grows proportionally to V + E. The closed_edges set also requires at the most O(E) additional space.

- Finding a Route: O((V + E) log V)
  Dijkstra's algorithm uses a min-heap to process waypoints in order of their shortest known travel time. Each vertex is processed, and each edge can be checked during the search. Heap operations take log time, resulting in O((V + E) log V) time complexity.

Overall, the adjacency list provides efficient graph storage, while the min-heap makes finding the shortest campus routes efficient too.