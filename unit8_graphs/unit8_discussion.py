from collections import deque


def bfs(graph, start):
    """
    Perform Breadth-First Search (BFS) traversal.

    BFS explores all neighboring nodes before moving
    to the next level of the graph.
    """

    # Return an empty list if the starting node does not exist
    if start not in graph:
        return []

    visited = set()
    traversal_order = []

    # A queue is used because BFS follows First-In, First-Out (FIFO)
    # behavior, allowing nodes to be explored level by level.
    queue = deque([start])

    visited.add(start)

    while queue:
        # Remove the next node waiting to be processed
        current = queue.popleft()

        # Record the node visit
        traversal_order.append(current)

        # Add all unvisited neighboring nodes to the queue
        # so they can be explored later.
        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    # Unlike DFS, BFS explores nearby nodes first
    # before moving farther away from the starting node.
    return traversal_order


def main():
    print("=================================================")
    print("UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)")
    print("=================================================")

    # This graph represents a streaming service recommendation network.
    # Each node is a movie and the edges represent similar content.
    graph = {
        "MovieA": ["MovieB", "MovieC"],
        "MovieB": ["MovieA", "MovieD", "MovieE"],
        "MovieC": ["MovieA", "MovieF"],
        "MovieD": ["MovieB"],
        "MovieE": ["MovieB", "MovieF"],
        "MovieF": ["MovieC", "MovieE"]
    }

    print("\n=== GRAPH STRUCTURE ===")

    # Display the graph using an adjacency list.
    for movie, connections in graph.items():
        print(f"{movie} -> {connections}")

    print("\nGraph Explanation:")
    print("The graph is stored as an adjacency list.")
    print("Each movie is connected to other movies that")
    print("could be recommended to a viewer.")

    print("\n=== BFS TRAVERSAL ===")

    start_node = "MovieA"

    traversal = bfs(graph, start_node)

    print(f"\nStarting Node: {start_node}")
    print("Traversal Order:", traversal)

    print("\nBFS Explanation:")
    print("BFS visits nodes level by level.")
    print("MovieA is visited first, followed by its")
    print("direct neighbors before moving deeper.")

    print("\n=== ADDING A NEW NODE ===")

    # Add a new movie recommendation to demonstrate
    # how changes affect graph traversal.
    graph["MovieG"] = ["MovieE"]
    graph["MovieE"].append("MovieG")

    print("Added MovieG connected to MovieE.")

    updated_traversal = bfs(graph, start_node)

    print("Updated Traversal Order:")
    print(updated_traversal)

    print("\nExplanation:")
    print("MovieG is now discovered during traversal")
    print("when BFS reaches MovieE.")

    print("\n=== EDGE CASE TESTS ===")

    # Edge Case 1: Different starting node
    print("\nEdge Case 1: Different Starting Node")
    print("Starting from MovieD:")
    print(bfs(graph, "MovieD"))

    print("Explanation:")
    print("Traversal begins at MovieD and spreads")
    print("through connected nodes from that point.")

    # Edge Case 2: Missing node
    print("\nEdge Case 2: Missing Start Node")
    print("Starting from MovieZ:")
    print(bfs(graph, "MovieZ"))

    print("Explanation:")
    print("MovieZ does not exist in the graph,")
    print("so an empty list is returned.")

    # Edge Case 3: Disconnected graph
    print("\nEdge Case 3: Disconnected Graph")

    disconnected_graph = {
        "A": ["B"],
        "B": ["A"],
        "C": []
    }

    print("Traversal starting at A:")
    print(bfs(disconnected_graph, "A"))

    print("Explanation:")
    print("Node C is disconnected and cannot be reached.")
    print("Only connected nodes are visited.")

    # Edge Case 4: Empty graph
    print("\nEdge Case 4: Empty Graph")

    empty_graph = {}

    print(bfs(empty_graph, "A"))

    print("Explanation:")
    print("An empty graph contains no nodes,")
    print("therefore traversal returns an empty list.")


if __name__ == "__main__":
    main()