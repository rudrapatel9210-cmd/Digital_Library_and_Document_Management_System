"""
Graph Data Structure Implementation for Digital Library System.
Models relationships, aisles, and cross-disciplinary connections
between different library sections and categories.
Includes Breadth-First Search (BFS) and Depth-First Search (DFS) traversals.

Student: PATEL RUDRAKUMAR BRIJESHBHAI (ADT26COMM0728)
"""

from collections import deque


class LibraryGraph:
    """
    Custom Graph implementation using an Adjacency List.
    Represents physical aisles and academic connections between library departments.
    """

    def __init__(self):
        """Initialize an empty adjacency list graph."""
        self.adjacency_list = {}

    def add_section(self, section_name):
        """
        Add a library section (vertex) to the graph.
        
        :param section_name: string title of the category/department
        """
        section_name = section_name.strip()
        if section_name not in self.adjacency_list:
            self.adjacency_list[section_name] = []
            return True
        return False

    def add_connection(self, section1, section2, bidirectional=True):
        """
        Connect two library sections with an edge (walkway / academic relation).
        
        :param section1: Starting section
        :param section2: Destination section
        :param bidirectional: If True, edge is undirected (two-way)
        """
        section1 = section1.strip()
        section2 = section2.strip()

        if section1 not in self.adjacency_list:
            self.add_section(section1)
        if section2 not in self.adjacency_list:
            self.add_section(section2)

        if section2 not in self.adjacency_list[section1]:
            self.adjacency_list[section1].append(section2)

        if bidirectional and section1 not in self.adjacency_list[section2]:
            self.adjacency_list[section2].append(section1)

    def get_sections(self):
        """Return a sorted list of all sections (vertices) in the graph."""
        return sorted(list(self.adjacency_list.keys()))

    def get_connected_sections(self, section_name):
        """Return the list of immediate neighbors connected to a given section."""
        return self.adjacency_list.get(section_name.strip(), [])

    def get_all_edges(self):
        """
        Return a list of unique undirected edges as (u, v) tuples.
        Useful for canvas rendering and visualization.
        """
        edges = set()
        for u, neighbors in self.adjacency_list.items():
            for v in neighbors:
                edge = tuple(sorted([u, v]))
                edges.add(edge)
        return list(edges)

    def bfs(self, start_section):
        """
        Breadth-First Search (BFS) traversal starting from start_section.
        Visits sections level-by-level using a FIFO queue.
        
        :param start_section: Initial section to begin BFS traversal
        :return: List of sections in BFS visitation order
        """
        start_section = start_section.strip()
        if start_section not in self.adjacency_list:
            print(f"Section '{start_section}' does not exist in graph.")
            return []

        visited = set([start_section])
        queue = deque([start_section])
        traversal_order = []

        while queue:
            current = queue.popleft()
            traversal_order.append(current)

            for neighbor in self.adjacency_list.get(current, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return traversal_order

    def dfs(self, start_section):
        """
        Depth-First Search (DFS) traversal starting from start_section.
        Explores as deep as possible along each branch before backtracking.
        
        :param start_section: Initial section to begin DFS traversal
        :return: List of sections in DFS visitation order
        """
        start_section = start_section.strip()
        if start_section not in self.adjacency_list:
            print(f"Section '{start_section}' does not exist in graph.")
            return []

        visited = set()
        traversal_order = []

        def _dfs_helper(node):
            visited.add(node)
            traversal_order.append(node)
            for neighbor in self.adjacency_list.get(node, []):
                if neighbor not in visited:
                    _dfs_helper(neighbor)

        _dfs_helper(start_section)
        return traversal_order

    def find_path(self, start_section, end_section):
        """
        Find the shortest unweighted path between two sections using BFS.
        
        :return: List representing path sequence, or empty list if no path exists
        """
        start_section = start_section.strip()
        end_section = end_section.strip()

        if start_section not in self.adjacency_list or end_section not in self.adjacency_list:
            return []

        if start_section == end_section:
            return [start_section]

        visited = set([start_section])
        queue = deque([[start_section]])

        while queue:
            path = queue.popleft()
            current = path[-1]

            for neighbor in self.adjacency_list.get(current, []):
                if neighbor == end_section:
                    return path + [neighbor]
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(path + [neighbor])

        return []

    def display_graph(self):
        """Print the complete adjacency list of library sections."""
        print("\n--- LIBRARY SECTION CONNECTIONS (ADJACENCY LIST) ---")
        for section in sorted(self.adjacency_list.keys()):
            neighbors = self.adjacency_list[section]
            conn_str = ", ".join(neighbors) if neighbors else "None (Isolated)"
            print(f"* [{section}] --> {conn_str}")
        print("-----------------------------------------------------")
