
# Campus Routing Program Design

## 1. Graph Diagram
This diagram shows the campus waypoints and connections.
Each number shows the travel time in minutes.

![Diagram failed to load or something](./Diagram.png)

The diagram is just for viewing purpose. 
The actual graph is defined by the WAYPOINTS and EDGES data in CampusMap.py.

## 2. Graph Representation
The graph is stored using an adjacency list.
The adjacency list is a dictionary where each key is a waypoint and its value is a list of neighboring waypoints and their weights.

For example:

```python
{
    "SCI": [
        ("BEC", 4),
        ("LIB", 3),
        ("UC", 3),
        ("HP", 3)
    ]
}
```

Each undirected connection is stored in both directions.
The graph contains 10 waypoints and 16 undirected connections.

## 3. Waypoint Coordinates
The WAYPOINTS dictionary in CampusMap.py stores the map coordinates of each waypoint.

Coordinates describe the positions of buildings on the campus map.
They are used for making a rough graph for viewing and it does not accurately show travel time.

The EDGES list stores the travel time between connected waypoints.
These weights are used by Dijkstra's algorithm.

## 4. Closed Connections
Closed connections are stored separately in the graph's closed_edges set.
Each closed connection is shown by a frozenset containing the two endpoints.

For example:

```python
frozenset(("SCI", "UC"))
```

This allows the connection to be recognized regardless of direction.

Closing an edge does not remove it from the adjacency list.
neighbors() checks closed_edges and returns only open connections.

Reopening an edge removes it from closed_edges, restoring access without rebuilding the graph.

## 5. Routing Algorithm
Dijkstra's algorithm finds the shortest travel time between two
waypoints.

The algorithm makes sure it has:
- A distance dictionary containing the shortest known travel time to each waypoint.
- A previous dictionary used to reconstruct the route.
- A priority queue that processes the waypoint with the smallest known distance first.

The algorithm uses neighbors() to obtain the currently open connections.
So, closed connections are automatically excluded from route calculations.

The resulting route contains the sequence of waypoints and the total travel time in minutes.
If no open route exists, the function says that no route is available.

## 6. Route Requests and Closures
A route request provides a starting waypoint and a destination.
The routing algorithm uses the current graph and its closure state to find the shortest available route.

For example, if SCI-UC is closed, the algorithm cannot travel directly between SCI and UC.
It must find another open route, if one exists.
Reopening SCI-UC allows the connection to be used again in route requests.

## 7. Daily Schedule Simulation
The daily schedule shows the locations a student must visit and the times noted with those activities.

Each schedule entry contains:
- A time or time range.
- The waypoint where the activity takes place.
- The activity or class information.

The simulation processes the schedule in chronological order.
For each activity, it requests a route from the student's current location to the next scheduled location.
The travel time is calculated using the shortest available route.
The student's location is updated after reaching the destination.
If a route cannot be found because of closed connections, the simulation reports that the destination is unreachable.
The simulation uses the current closure state for each route request, allowing closures to affect later travel.

## 9. Program Components
The program is divided into three main components.

### CampusMap.py
Contains the supplied waypoint coordinates and weighted connections.

### pathfinder.py
Contains the Graph class, closure handling, and shortest-path routing using Dijkstra's algorithm.

### Simulation
Processes the student's daily schedule and requests routes between scheduled activities.