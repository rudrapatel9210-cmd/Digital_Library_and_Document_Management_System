"""
Test Script: Library Stack Implementation (LIFO & Undo)
Tests push, pop, peek, is_empty, size, display, and empty stack handling.

Student: PATEL RUDRAKUMAR BRIJESHBHAI (ADT26COMM0728)
"""

from structure.stack import LibraryStack

print("=" * 60)
print("TESTING LIBRARY STACK (LIFO)")
print("=" * 60)

stack = LibraryStack()
print(f"Initial stack empty: {stack.is_empty()}, size: {stack.size()}")

# 1. Edge Case: Pop and peek on empty stack
print("\nAttempting pop on empty stack:")
res = stack.pop()
assert res is None, "Popping an empty stack must return None."

print("Attempting peek on empty stack:")
peek_res = stack.peek()
assert peek_res is None, "Peeking an empty stack must return None."

# 2. Push operations
print("\nPushing 3 library operations onto stack...")
stack.push({"action": "ADD_BOOK", "details": "Added 'Introduction to Algorithms' (ID 101)"})
stack.push({"action": "ISSUE_BOOK", "details": "Issued book ID 101 to member ID 1001"})
stack.push({"action": "RETURN_BOOK", "details": "Returned book ID 101 by member ID 1001"})

print(f"Stack size after 3 pushes: {stack.size()}")
assert stack.size() == 3

# 3. Peek top operation
top = stack.peek()
print(f"\nPeek Top Operation: {top['action']} -> {top['details']}")
assert top["action"] == "RETURN_BOOK"

# 4. Display stack
stack.display()

# 5. Pop operation (LIFO verification)
popped1 = stack.pop()
print(f"\nPopped Top (LIFO): {popped1['action']}")
assert popped1["action"] == "RETURN_BOOK"
assert stack.size() == 2

popped2 = stack.pop()
print(f"Popped Next (LIFO): {popped2['action']}")
assert popped2["action"] == "ISSUE_BOOK"
assert stack.size() == 1

# 6. Clear stack
stack.clear()
print(f"\nStack size after clear: {stack.size()}")
assert stack.is_empty()

print("All Stack tests passed successfully!\n")
