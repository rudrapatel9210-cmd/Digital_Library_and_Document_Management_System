"""
Test Script: Binary Search Tree (BST) Implementation
Tests insertion, searching, inorder traversal, preorder traversal,
postorder traversal, deletion (0, 1, 2 children), and tree display.

Student: PATEL RUDRAKUMAR BRIJESHBHAI (ADT26COMM0728)
"""

from structure.binary_search_tree import BinarySearchTree

print("=" * 60)
print("TESTING BINARY SEARCH TREE (BST)")
print("=" * 60)

tree = BinarySearchTree()
print(f"Initial tree empty: {tree.is_empty()}, size: {tree.size()}")

# 1. Insert Book IDs
book_ids = [105, 102, 115, 101, 104, 110, 120, 108]
print(f"\nInserting Book IDs: {book_ids}")
for bid in book_ids:
    tree.insert(bid, {"id": bid, "title": f"Sample Book {bid}"})

print(f"Tree size after insertions: {tree.size()}")

# 2. Inorder Traversal (Should be sorted ascending)
inorder_result = [b["id"] if isinstance(b, dict) else b for b in tree.inorder()]
print(f"\nInorder Traversal (Sorted Ascending): {inorder_result}")
assert inorder_result == sorted(book_ids), "Inorder traversal must produce sorted list!"

# 3. Preorder and Postorder
print(f"Preorder Traversal:  {tree.preorder()}")
print(f"Postorder Traversal: {tree.postorder()}")

# 4. Search operations
print("\nSearching for existing Book ID 104:")
res, comps = tree.search(104)
print(f"Result: {res} | Comparisons: {comps}")
assert res is not None and res["id"] == 104

print("\nSearching for non-existing Book ID 999:")
res_none, comps_none = tree.search(999)
print(f"Result: {res_none} | Comparisons: {comps_none}")
assert res_none is None

# 5. Tree ASCII diagram
print("\nTree Structure Diagram:")
print(tree.get_ascii_tree())

# 6. Deletion tests
print("\n--- DELETION TESTS ---")
# Case 1: Delete leaf node (108)
print("Deleting leaf node (108)...")
del1 = tree.delete(108)
print(f"Deleted: {del1}, Inorder now: {[b['id'] for b in tree.inorder()]}")
assert 108 not in [b["id"] for b in tree.inorder()]

# Case 2: Delete node with 1 child (110)
print("Deleting node with single child (110)...")
del2 = tree.delete(110)
print(f"Deleted: {del2}, Inorder now: {[b['id'] for b in tree.inorder()]}")
assert 110 not in [b["id"] for b in tree.inorder()]

# Case 3: Delete root node with 2 children (105)
print("Deleting root node with 2 children (105)...")
del3 = tree.delete(105)
print(f"Deleted: {del3}, Inorder now: {[b['id'] for b in tree.inorder()]}")
assert 105 not in [b["id"] for b in tree.inorder()]

print(f"\nFinal BST Size: {tree.size()}")
print("All Binary Search Tree tests passed successfully!\n")
