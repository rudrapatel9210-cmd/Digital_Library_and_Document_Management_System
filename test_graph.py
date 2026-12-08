"""
Test Script: Library Graph Implementation (BFS & DFS)
Tests section node additions, edge connections, neighbor lookup,
Breadth-First Search (BFS), Depth-First Search (DFS), and shortest path.

Student: PATEL RUDRAKUMAR BRIJESHBHAI (ADT26COMM0728)
"""

from structure.graph import LibraryGraph
from data.sample_data import library_categories, category_connections

print("=" * 60)
print("TESTING LIBRARY GRAPH (BFS & DFS)")
print("=" * 60)

graph = LibraryGraph()

# 1. Add Sections
print("Adding library sections...")
for cat in library_categories:
    graph.add_section(cat)

sections = graph.get_sections()
print(f"Total Sections ({len(sections)}): {sections}")
assert len(sections) == len(library_categories)

# 2. Add Connections
print("\nConnecting library sections with aisles/cross-disciplinary relations...")
for s1, s2 in category_connections:
    graph.add_connection(s1, s2)

# 3. Display Graph
graph.display_graph()

# 4. Check Neighbors
print("\nChecking immediate neighbors of 'Computer Science':")
cs_neighbors = graph.get_connected_sections("Computer Science")
print(f"Neighbors of Computer Science: {cs_neighbors}")
assert "Data Science" in cs_neighbors
assert "Mathematics" in cs_neighbors
assert "Engineering" in cs_neighbors

# 5. Breadth-First Search (BFS) Traversal
print("\n--- BREADTH-FIRST SEARCH (BFS) ---")
print("Starting BFS from 'Computer Science' (Level by level using FIFO Queue):")
bfs_order = graph.bfs("Computer Science")
print(" -> ".join(bfs_order))
assert bfs_order[0] == "Computer Science"
assert len(bfs_order) == len(library_categories)

# 6. Depth-First Search (DFS) Traversal
print("\n--- DEPTH-FIRST SEARCH (DFS) ---")
print("Starting DFS from 'Computer Science' (Depth exploration using Backtracking/Recursion):")
dfs_order = graph.dfs("Computer Science")
print(" -> ".join(dfs_order))
assert dfs_order[0] == "Computer Science"
assert len(dfs_order) == len(library_categories)

# 7. Shortest Path Finder
print("\n--- SHORTEST PATH FINDING ---")
print("Finding shortest path from 'Engineering' to 'Literature':")
path = graph.find_path("Engineering", "Literature")
print(f"Shortest Path: {' -> '.join(path)} ({len(path)-1} transitions)")
assert path[0] == "Engineering" and path[-1] == "Literature"

# 8. Edge Case: Non-existent section
print("\nHandling search on non-existent section 'Astronomy':")
empty_bfs = graph.bfs("Astronomy")
assert empty_bfs == []

print("\nAll Library Graph tests passed successfully!\n")
