"""
Test Script: Singly Linked List Implementation
Tests insertion at beginning, append at end, searching by ID,
deletion by ID (head, middle, tail, not found), and traversal.

Student: PATEL RUDRAKUMAR BRIJESHBHAI (ADT26COMM0728)
"""

from structure.linked_list import DocumentLinkedList

print("=" * 60)
print("TESTING SINGLY LINKED LIST")
print("=" * 60)

ll = DocumentLinkedList()
print(f"Initial list empty: {ll.is_empty()}, size: {ll.size()}")

# 1. Edge Case: Delete on empty list
print("\nAttempting delete on empty linked list:")
res = ll.delete_by_id(501)
assert res is None, "Deleting from empty linked list must return None."

# 2. Append elements
sample_docs = [
    {"id": 501, "title": "Data Structures Lecture Notes", "format": "PDF"},
    {"id": 502, "title": "Machine Learning Research Survey", "format": "PDF"},
    {"id": 503, "title": "Linear Algebra Formula Sheet", "format": "PDF"},
    {"id": 504, "title": "Financial Modeling Template", "format": "XLSX"}
]

print("\nAppending 4 sample document records...")
for doc in sample_docs:
    ll.append(doc)

print(f"Linked List size: {ll.size()}")
assert ll.size() == 4
ll.display()

# 3. Insert at beginning
print("\nInserting document at beginning (head)...")
head_doc = {"id": 500, "title": "Library User Guide Manual", "format": "PDF"}
ll.insert_at_beginning(head_doc)
print(f"New size after prepend: {ll.size()}")
assert ll.size() == 5
assert ll.head.data["id"] == 500

# 4. Search by ID
print("\nSearching for Document ID 502:")
found = ll.search_by_id(502)
print(f"Found: {found}")
assert found is not None and found["id"] == 502

print("\nSearching for non-existing Document ID 999:")
not_found = ll.search_by_id(999)
print(f"Found: {not_found}")
assert not_found is None

# 5. Delete operations
print("\n--- DELETION TESTS ---")
# Case 1: Delete head node (500)
print("1. Deleting head node (ID 500)...")
del_head = ll.delete_by_id(500)
assert del_head["id"] == 500
assert ll.head.data["id"] == 501

# Case 2: Delete middle node (503)
print("2. Deleting middle node (ID 503)...")
del_mid = ll.delete_by_id(503)
assert del_mid["id"] == 503

# Case 3: Delete tail node (504)
print("3. Deleting tail node (ID 504)...")
del_tail = ll.delete_by_id(504)
assert del_tail["id"] == 504

# Case 4: Delete non-existing ID (888)
print("4. Deleting non-existing ID (ID 888)...")
del_none = ll.delete_by_id(888)
assert del_none is None

print(f"\nFinal Linked List Size: {ll.size()}")
assert ll.size() == 2
ll.display()

print("All Linked List tests passed successfully!\n")
