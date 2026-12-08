"""
Test Script: Library Management Domain Functions
Tests book management, duplicate validation, document management,
member registration, book issue, return, reservation integration,
undo operations via Stack, and dashboard metrics.

Student: PATEL RUDRAKUMAR BRIJESHBHAI (ADT26COMM0728)
"""

from data.sample_data import (
    books,
    documents,
    members,
    issued_records,
    sample_reservations
)

from structure.stack import LibraryStack
from structure.queue import ReservationQueue
from structure.linked_list import DocumentLinkedList
from structure.binary_search_tree import BinarySearchTree

from library.library_functions import (
    add_book,
    update_book,
    delete_book,
    find_book_by_id,
    find_book_by_isbn,
    add_document,
    delete_document,
    register_member,
    find_member_by_id,
    issue_book,
    return_book,
    reserve_book,
    undo_last_operation,
    get_dashboard_metrics
)

print("=" * 60)
print("TESTING LIBRARY DOMAIN FUNCTIONS & WORKFLOWS")
print("=" * 60)

# Setup test copies and structures
test_books = [dict(b) for b in books]
test_docs = [dict(d) for d in documents]
test_members = [dict(m) for m in members]
test_issues = [dict(r) for r in issued_records]

test_stack = LibraryStack()
test_queue = ReservationQueue()
for r in sample_reservations:
    test_queue.enqueue(dict(r))

test_issue_ll = DocumentLinkedList()
for rec in test_issues:
    if rec["status"] == "Active":
        test_issue_ll.append(rec)

test_doc_ll = DocumentLinkedList()
for doc in test_docs:
    test_doc_ll.append(doc)

test_bst = BinarySearchTree()
for b in test_books:
    test_bst.insert(b["id"], b)

# 1. Add Book & Duplicate ISBN Validation
print("\n1. Testing Add Book & Duplicate Prevention:")
new_b, err = add_book(test_books, test_bst, test_stack,
                      "Structure and Interpretation of Computer Programs",
                      "Harold Abelson", "Computer Science",
                      "978-0262510875", 1996, 657, "CS-05-B")
assert err is None
print(f"  * Successfully added Book ID {new_b['id']}")

# Attempt duplicate ISBN
dup_b, dup_err = add_book(test_books, test_bst, test_stack,
                          "Duplicate ISBN Book", "Author", "Computer Science",
                          "978-0262510875", 2020)
assert dup_b is None and "already exists" in dup_err
print(f"  * Duplicate ISBN rejected correctly: '{dup_err}'")

# 2. Update Book
print("\n2. Testing Update Book:")
updated, u_err = update_book(test_books, test_bst, new_b["id"], title="SICP 2nd Edition")
assert u_err is None and updated["title"] == "SICP 2nd Edition"
print(f"  * Updated Title: {updated['title']}")

# 3. Prevent Deleting Issued Book
print("\n3. Testing Delete Safeguard on Issued Book:")
del_fail, del_err = delete_book(test_books, test_bst, test_stack, 102) # Book 102 is initially Issued
assert del_fail is False and "currently ISSUED" in del_err
print(f"  * Deletion of issued book safely blocked: '{del_err}'")

# 4. Member Registration
print("\n4. Testing Member Registration:")
new_m, m_err = register_member(test_members, "Dhruv Joshi", "dhruv.j@univ.edu", "+91-9999988888", "Student")
assert m_err is None and new_m["name"] == "Dhruv Joshi"
print(f"  * Registered Member #{new_m['id']}: {new_m['name']}")

# 5. Book Issue & Return Cycle
print("\n5. Testing Book Issue & Return Cycle:")
# Issue book 101 to member 1001
issue_rec, iss_err = issue_book(test_books, test_members, test_issues, test_issue_ll, test_stack, 101, 1001)
assert iss_err is None and issue_rec["status"] == "Active"
assert find_book_by_id(test_books, 101)["status"] == "Issued"
print(f"  * Book 101 successfully issued (Issue #{issue_rec['issue_id']})")

# Attempt re-issue of already issued book
re_iss, re_err = issue_book(test_books, test_members, test_issues, test_issue_ll, test_stack, 101, 1002)
assert re_iss is None and "ALREADY ISSUED" in re_err
print(f"  * Re-issue blocked correctly: '{re_err}'")

# Return book 102 (which has a waiting reservation)
print("\n6. Testing Return with Automatic Reservation Notification:")
ret_rec, next_res = return_book(test_books, test_issues, test_issue_ll, test_queue, test_stack, 102)
assert ret_rec is not None and ret_rec["status"] == "Returned"
assert find_book_by_id(test_books, 102)["status"] == "Available"
assert next_res is not None and next_res["book_id"] == 102
print(f"  * Book 102 returned. Next waiting member notified: {next_res['member_name']} (Res #{next_res['reservation_id']})")

# 7. Stack Undo Test
print("\n7. Testing Undo Operation via Stack (LIFO):")
print(f"  * Stack depth before undo: {test_stack.size()}")
last_action = test_stack.peek()["action"]
print(f"  * Top action to undo: {last_action}")
undo_ok, undo_msg = undo_last_operation(test_stack, test_books, test_docs, test_issues,
                                        test_bst, test_issue_ll, test_doc_ll, test_queue)
assert undo_ok is True
print(f"  * Undo result: {undo_msg}")

# 8. Dashboard Metrics
print("\n8. Testing Dashboard Metrics:")
stats = get_dashboard_metrics(test_books, test_docs, test_members, test_issues, test_queue)
print(f"  * Total Books: {stats['total_books']}")
print(f"  * Available Books: {stats['available_books']}")
print(f"  * Issued Books: {stats['issued_books']}")
print(f"  * Total Documents: {stats['total_documents']}")
print(f"  * Total Members: {stats['total_members']}")
print(f"  * Pending Reservations: {stats['pending_reservations']}")

print("\nAll Library Domain tests passed successfully!\n")
