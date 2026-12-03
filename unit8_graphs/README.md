# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.

Implementation

1. Graph Creation

I used a Python dictionary to make an adjacency list. Each of the movies I added was a node in the graph, while each edge signified that the two movies shared either similar genres or themes. I added six movies namely: Inception, Interstellar, The Matrix, Arrival, Dune and Blade Runner, which each had multiple connections to other movies to illustrate the graph's complexity.

2. Breadth-First Search (BFS)

I was able to perform BFS using the deque from Python's collections module. I used the notion of a queue for managing the order in which nodes were visited in BFS. I also used a visited set for the purpose of tracking nodes I had already been to, and an extra list for recording the order of the traversal.

The algorithm was started from a specified node and then proceeded to the nodes directly connected to it.

3. Updating the Graph

I have added another movie "Everything Everywhere All at Once" to demonstrate how we can use the graph for a bigger scope. I have connected the new movie to both Dune and Blade Runner via adjacent edges in the adjacency list. Once the addition was made, I performed BFS one more time to see how the algorithm's behavior was impacted.

4. Edge Case Tests

I was testing out the BFS algorithm with three different edge cases, and each one of them worked perfectly:

- Changing the starting node: BFS performed traversal correctly from Dune while returning nodes in a new order.
- If starting node wasn't there: BFS returned empty lists instead of giving any error, for the nodes missing from the graph.
- Empty graph: The algorithm returned an empty list since there were no nodes to process at all.

The set of test cases proved that this code handled various scenarios with different starting points in a safe way.

Real World Implications

This project showed how a BFS could be applied in a recommendation system of a media-on-demand platform, like Netflix or YouTube, for example. To explain it in a clear way, a streaming platform may use BFS to find movies that are associated directly with a movie a user liked due to similar genres or content. It can be done by using the movie itself as the starting point of traversal and then visiting all its neighbors, and eventually more distant ones.

BFS can serve a useful role for providing a user a variety of content with close relationships to their preferences. One advantage of this algorithm is that it processes all nodes level by level. BFS's complexity is O(V + E), which means it is efficient for traversing graphs in large size.

Steps to Run the Code

1. Make sure Python 3 is installed.
2. Open the CMSC 315 - DISCUSSION project in IntelliJ.
3. Navigate to the unit8_graphs folder.
4. Open the Python starter file.
5. Run the following command using the actual Python filename:

python3 unit8_discussion.py

Results

The application ran perfectly to generate a graph displaying six movies and their relations. The BFS algorithm searched this graph from Inception and displayed the graph nodes level by level.

I then added another movie and ran the traversal. I also tested three edge cases: a different starting node, a non-existing starting node, and an empty graph. In each of these situations, the program worked flawlessly and there were no issues.

Conclusion

This assignment demonstrated to me how relationships between different objects can be represented with graphs and Breadth-First Search. Through the assignment I was able to learn the concept behind using a queue as the traversal tool, and a visited set to ensure that each node was processed only once. It also showed that in some instances BFS would traverse to neighbor nodes before exploring the next level of nodes.

Though BFS is very useful in unweighted graph scenarios when looking for the shortest path to a destination, DFS could be more appropriate when one needs to explore deeper connections within the graph or follow a specific path through the graph.

In both cases there were advantages with using the algorithm depending on the issue at hand. In summary, this assignment provided insight into how graph traversal could be employed for recommendation systems and applications that deal with connected data.


