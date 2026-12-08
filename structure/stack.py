"""
Stack Data Structure Implementation for Digital Library System.
Uses LIFO (Last-In-First-Out) order to track recent library operations
and support Undo functionality.

Student: PATEL RUDRAKUMAR BRIJESHBHAI (ADT26COMM0728)
"""

from datetime import datetime


class LibraryStack:
    """
    A custom Stack data structure implemented manually using Python list.
    Follows Last-In-First-Out (LIFO) principle.
    """

    def __init__(self):
        """Initialize an empty stack."""
        self.stack = []

    def push(self, operation):
        """
        Push a new operation record onto the top of the stack.
        
        :param operation: dict containing operation details
                         (e.g., action, details, timestamp, data)
        """
        if isinstance(operation, dict) and "timestamp" not in operation:
            operation["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.stack.append(operation)

    def pop(self):
        """
        Remove and return the most recent operation from the top of the stack.
        Returns None if the stack is empty.
        """
        if self.is_empty():
            print("Stack Underflow: Stack is empty. No operation to undo or pop.")
            return None
        return self.stack.pop()

    def peek(self):
        """
        View the most recent operation without removing it from the stack.
        Returns None if the stack is empty.
        """
        if self.is_empty():
            print("Stack is empty. Nothing to peek.")
            return None
        return self.stack[-1]

    def is_empty(self):
        """Check whether the stack contains any operations."""
        return len(self.stack) == 0

    def size(self):
        """Return the number of operations currently in the stack."""
        return len(self.stack)

    def get_all(self):
        """
        Return all operations as a list from top to bottom (most recent first).
        Useful for UI tables and history logs.
        """
        return list(reversed(self.stack))

    def clear(self):
        """Clear all operations from the stack."""
        self.stack.clear()

    def display(self):
        """Display all operations in the stack from top to bottom."""
        if self.is_empty():
            print("Stack is empty. No recent operations recorded.")
            return

        print("\n--- RECENT OPERATIONS STACK (TOP TO BOTTOM / LIFO) ---")
        for index, item in enumerate(reversed(self.stack), 1):
            if isinstance(item, dict):
                action = item.get("action", "UNKNOWN")
                details = item.get("details", "")
                ts = item.get("timestamp", "")
                print(f"{index}. [{ts}] {action}: {details}")
            else:
                print(f"{index}. {item}")
        print("------------------------------------------------------")
