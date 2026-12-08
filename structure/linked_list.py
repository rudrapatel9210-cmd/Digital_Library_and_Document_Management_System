"""
Singly Linked List Implementation for Digital Library System.
Used to maintain issued book records and recently added digital documents.

Student: PATEL RUDRAKUMAR BRIJESHBHAI (ADT26COMM0728)
"""


class Node:
    """
    A single node in the Singly Linked List.
    Contains data and a reference to the next node.
    """

    def __init__(self, data):
        self.data = data
        self.next = None


class DocumentLinkedList:
    """
    Custom Singly Linked List for managing records (e.g. issued books or digital documents).
    Supports insertion at beginning/end, deletion by ID, searching, and traversal.
    """

    def __init__(self):
        """Initialize an empty linked list."""
        self.head = None
        self._count = 0

    def is_empty(self):
        """Check if linked list is empty."""
        return self.head is None

    def size(self):
        """Return the count of nodes in the linked list."""
        return self._count

    def insert_at_beginning(self, data):
        """
        Insert a new node at the beginning (head) of the linked list.
        O(1) time complexity.
        """
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        self._count += 1

    def append(self, data):
        """
        Insert a new node at the end (tail) of the linked list.
        O(n) time complexity.
        """
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            self._count += 1
            return

        current = self.head
        while current.next is not None:
            current = current.next

        current.next = new_node
        self._count += 1

    def search_by_id(self, item_id, id_key="id"):
        """
        Search for a record by its identifier.
        
        :param item_id: The ID value to find (e.g., 501, 101, 201)
        :param id_key: The dictionary key representing the ID
        :return: Found record dict or None
        """
        current = self.head
        while current is not None:
            if isinstance(current.data, dict) and current.data.get(id_key) == item_id:
                return current.data
            elif current.data == item_id:
                return current.data
            current = current.next
        return None

    def delete_by_id(self, item_id, id_key="id"):
        """
        Delete a node from the linked list by matching ID.
        Properly adjusts pointer references.
        
        :param item_id: ID of the record to remove
        :param id_key: Key name in record dict
        :return: The deleted data dictionary if found, else None
        """
        if self.head is None:
            print("Linked List is empty. Nothing to delete.")
            return None

        # Case 1: The head node holds the target ID
        head_match = (
            isinstance(self.head.data, dict) and self.head.data.get(id_key) == item_id
        ) or (self.head.data == item_id)

        if head_match:
            deleted_data = self.head.data
            self.head = self.head.next
            self._count -= 1
            return deleted_data

        # Case 2: Node is in middle or end
        current = self.head
        while current.next is not None:
            next_match = (
                isinstance(current.next.data, dict) and current.next.data.get(id_key) == item_id
            ) or (current.next.data == item_id)

            if next_match:
                deleted_data = current.next.data
                current.next = current.next.next
                self._count -= 1
                return deleted_data

            current = current.next

        print(f"Record with {id_key}={item_id} not found in Linked List.")
        return None

    def to_list(self):
        """
        Traverse the linked list and return all records as a standard Python list.
        Useful for displaying in GUI Treeviews and loops.
        """
        records = []
        current = self.head
        while current is not None:
            records.append(current.data)
            current = current.next
        return records

    def display(self):
        """
        Traverse and print all nodes in the linked list with visual pointers.
        """
        if self.head is None:
            print("Linked List is empty.")
            return

        current = self.head
        print("\n--- LINKED LIST TRAVERSAL ---")
        chain = []
        while current is not None:
            if isinstance(current.data, dict):
                label = current.data.get("title") or current.data.get("book_title") or str(current.data.get("id"))
                chain.append(f"[{label}]")
            else:
                chain.append(f"[{current.data}]")
            current = current.next
        print(" -> ".join(chain) + " -> NULL")
        print(f"Total Nodes: {self._count}")
        print("-----------------------------")
