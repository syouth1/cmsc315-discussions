"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """

    # Check whether the graph is empty or the starting node is missing.
    if not graph or start not in graph:
        return []

    # Create a queue containing the starting node.
    # A queue follows FIFO (First In, First Out), which allows BFS
    # to visit nodes in the order they are discovered.
    queue = deque([start])

    # Keep track of visited nodes to prevent duplicate visits.
    visited = {start}

    # Store the order in which nodes are visited.
    traversal_order = []

    while queue:
        # Remove the first node from the queue.
        current = queue.popleft()
        traversal_order.append(current)

        # Add unvisited neighbors to the queue.
        # This allows BFS to visit immediate neighbors before
        # exploring nodes at the next level.
        for neighbor in graph.get(current, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    # BFS explores nodes level by level, while DFS explores
    # one path as deeply as possible before backtracking.
    return traversal_order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    # Each node represents a movie in a streaming platform.
    # Each edge represents a connection between movies with similar
    # genres, themes, or viewer preferences.
    graph = {
        "Inception": ["Interstellar", "The Matrix"],
        "Interstellar": ["Inception", "Arrival", "Dune"],
        "The Matrix": ["Inception", "Blade Runner"],
        "Arrival": ["Interstellar", "Dune"],
        "Dune": ["Interstellar", "Arrival", "Blade Runner"],
        "Blade Runner": ["The Matrix", "Dune"]
    }

    print("\n=== GRAPH STRUCTURE ===")

    # Display each movie and its connected movies.
    for movie, connections in graph.items():
        print(f"{movie}: {connections}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")

    # Start BFS at Inception.
    # BFS first visits Inception's immediate neighbors before
    # moving to the next level of connected movies.
    start_node = "Inception"
    traversal_order = bfs(graph, start_node)

    print(f"Starting Node: {start_node}")
    print(f"BFS Traversal Order: {traversal_order}")

    # Add a new movie and connect it to two existing movies.
    # This demonstrates how additional connections can expand the graph.
    graph["Everything Everywhere All at Once"] = ["Dune", "Blade Runner"]
    graph["Dune"].append("Everything Everywhere All at Once")
    graph["Blade Runner"].append("Everything Everywhere All at Once")

    print("\n=== UPDATED GRAPH ===")

    # Display the updated graph structure.
    for movie, connections in graph.items():
        print(f"{movie}: {connections}")

    # Perform BFS again to show the effect of adding the new movie.
    updated_traversal = bfs(graph, start_node)
    print(f"Updated BFS Traversal Order: {updated_traversal}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Edge Case 1: Start BFS from a different node.
    # The traversal order changes because BFS starts from Dune instead.
    different_start = "Dune"
    print(f"\nStarting from a different node: {different_start}")
    print(f"Traversal Order: {bfs(graph, different_start)}")

    # Edge Case 2: Use a starting node that does not exist.
    # BFS safely returns an empty list instead of producing an error.
    missing_start = "Unknown Movie"
    print(f"\nTesting a missing starting node: {missing_start}")
    print(f"Traversal Order: {bfs(graph, missing_start)}")

    # Edge Case 3: Test an empty graph.
    # Since there are no nodes to visit, BFS returns an empty list.
    empty_graph = {}
    print("\nTesting an empty graph:")
    print(f"Traversal Order: {bfs(empty_graph, 'Inception')}")

    # Edge Case 4: Test a graph containing only one node.
    # BFS visits the single starting node and then stops.
    single_node_graph = {"Inception": []}
    print("\nTesting a graph with only one node:")
    print(f"Traversal Order: {bfs(single_node_graph, 'Inception')}")


if __name__ == "__main__":
    main()
