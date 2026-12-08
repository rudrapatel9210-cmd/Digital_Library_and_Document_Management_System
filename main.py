"""
Digital Library & Document Management System - Command Line Interface (CLI).
Interactive console menu providing comprehensive access to all manual
data structures (List, Linked List, Stack, Queue, BST, Graph, BFS, DFS, Linear & Binary Search, Bubble & Insertion Sort).

Student: PATEL RUDRAKUMAR BRIJESHBHAI
Roll Number: ADT26COMM0728
Project Title: Digital Library & Document Management System
Course: Data Structures and Algorithms Mini Project
"""

import sys
from data.sample_data import (
    books,
    documents,
    members,
    issued_records,
    sample_reservations,
    library_categories,
    category_connections
)

from structure.stack import LibraryStack
from structure.queue import ReservationQueue
from structure.linked_list import DocumentLinkedList
from structure.binary_search_tree import BinarySearchTree
from structure.graph import LibraryGraph

from library.search_sort import (
    linear_search_books,
    binary_search_books_by_id,
    bubble_sort_books,
    insertion_sort_books
)

from library.library_functions import (
    add_book,
    update_book,
    delete_book,
    find_book_by_id,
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


def display_banner():
    print("=" * 65)
    print("      DIGITAL LIBRARY & DOCUMENT MANAGEMENT SYSTEM")
    print("      Student: PATEL RUDRAKUMAR BRIJESHBHAI (ADT26COMM0728)")
    print("=" * 65)


def display_menu():
    print("\n" + "=" * 50)
    print("                 MAIN MENU")
    print("=" * 50)
    print("1.  View All Books Catalogue (List)")
    print("2.  Add New Book")
    print("3.  Update Book Details")
    print("4.  Delete Book Record")
    print("5.  View Digital Documents")
    print("6.  Add Digital Document")
    print("7.  View & Register Members")
    print("8.  Issue a Book to Member")
    print("9.  Return an Issued Book")
    print("10. Manage Reservation Waiting Queue (Queue - FIFO)")
    print("11. Search Books (Linear & Binary Search)")
    print("12. Sort Books (Bubble & Insertion Sort)")
    print("13. Manage Singly Linked List (Active Issues)")
    print("14. Manage Operations Stack & Undo (Stack - LIFO)")
    print("15. Binary Search Tree (BST) Index & Traversals")
    print("16. Library Graph & Section Traversals (BFS / DFS)")
    print("17. View Dashboard Summary Metrics")
    print("18. Exit Application")
    print("=" * 50)


def main():
    display_banner()

    # --------------------------------------------------------------------------
    # Initialize all manual data structures with sample data
    # --------------------------------------------------------------------------
    print("\n[INIT] Initializing data structures...")

    # 1. Stack for operation logs and undo
    op_stack = LibraryStack()

    # 2. FIFO Queue for reservations
    res_queue = ReservationQueue()
    for res in sample_reservations:
        res_queue.enqueue(res)

    # 3. Linked List for active issued books
    issue_linked_list = DocumentLinkedList()
    for rec in issued_records:
        if rec.get("status") == "Active":
            issue_linked_list.append(rec)

    # Linked List for documents
    doc_linked_list = DocumentLinkedList()
    for doc in documents:
        doc_linked_list.append(doc)

    # 4. Binary Search Tree for Book IDs
    book_bst = BinarySearchTree()
    for b in books:
        book_bst.insert(b["id"], b)

    # 5. Graph for library categories and sections
    lib_graph = LibraryGraph()
    for cat in library_categories:
        lib_graph.add_section(cat)
    for c1, c2 in category_connections:
        lib_graph.add_connection(c1, c2)

    print(f"[INIT] Loaded {len(books)} books, {len(documents)} documents, "
          f"{len(members)} members, {res_queue.size()} reservations, and {len(lib_graph.get_sections())} sections.")

    while True:
        display_menu()
        choice = input("Enter choice (1-18): ").strip()

        # 1. View All Books
        if choice == "1":
            print("\n--- ALL BOOKS IN CATALOGUE ---")
            print(f"{'ID':<5} {'Title':<35} {'Author':<20} {'Category':<18} {'Year':<6} {'Status':<10}")
            print("-" * 100)
            for b in books:
                print(f"{b['id']:<5} {b['title'][:33]:<35} {b['author'][:18]:<20} {b['category'][:16]:<18} {b['year']:<6} {b['status']:<10}")
            print(f"Total Books: {len(books)}")

        # 2. Add New Book
        elif choice == "2":
            print("\n--- ADD NEW BOOK ---")
            title = input("Enter Book Title: ").strip()
            author = input("Enter Author: ").strip()
            category = input("Enter Category (e.g. Computer Science, Mathematics, Business): ").strip()
            isbn = input("Enter ISBN (e.g. 978-0132350884): ").strip()
            try:
                year = int(input("Enter Publication Year: ").strip())
                pages = int(input("Enter Page Count: ").strip() or "250")
            except ValueError:
                print("[ERROR] Year and Page count must be integers.")
                continue
            rack = input("Enter Shelf/Rack Location (e.g. CS-05-A): ").strip() or "GEN-01"

            new_book, err = add_book(books, book_bst, op_stack, title, author, category, isbn, year, pages, rack)
            if err:
                print(f"[ERROR] {err}")
            else:
                print(f"[SUCCESS] Book added successfully! Assigned Book ID: {new_book['id']}")

        # 3. Update Book Details
        elif choice == "3":
            print("\n--- UPDATE BOOK DETAILS ---")
            try:
                b_id = int(input("Enter Book ID to update: ").strip())
            except ValueError:
                print("[ERROR] Invalid Book ID.")
                continue

            book = find_book_by_id(books, b_id)
            if not book:
                print(f"[ERROR] Book with ID {b_id} not found.")
                continue

            print(f"Current Title: {book['title']} | Author: {book['author']} | Category: {book['category']}")
            new_title = input("Enter new title (press Enter to keep current): ").strip()
            new_author = input("Enter new author (press Enter to keep current): ").strip()
            new_cat = input("Enter new category (press Enter to keep current): ").strip()
            new_rack = input("Enter new rack (press Enter to keep current): ").strip()

            updated, err = update_book(books, book_bst, b_id,
                                       title=new_title or None,
                                       author=new_author or None,
                                       category=new_cat or None,
                                       rack=new_rack or None)
            if err:
                print(f"[ERROR] {err}")
            else:
                print(f"[SUCCESS] Book ID {b_id} updated successfully.")

        # 4. Delete Book Record
        elif choice == "4":
            print("\n--- DELETE BOOK RECORD ---")
            try:
                b_id = int(input("Enter Book ID to delete: ").strip())
            except ValueError:
                print("[ERROR] Invalid Book ID.")
                continue

            success, err = delete_book(books, book_bst, op_stack, b_id)
            if success:
                print(f"[SUCCESS] Book ID {b_id} deleted successfully.")
            else:
                print(f"[ERROR] {err}")

        # 5. View Digital Documents
        elif choice == "5":
            print("\n--- DIGITAL DOCUMENTS CATALOGUE ---")
            print(f"{'ID':<6} {'Title':<40} {'Category':<18} {'Format':<8} {'Size (MB)':<10}")
            print("-" * 90)
            for d in documents:
                print(f"{d['id']:<6} {d['title'][:38]:<40} {d['category'][:16]:<18} {d['format']:<8} {d['size_mb']:<10}")
            print(f"Total Digital Documents: {len(documents)}")

        # 6. Add Digital Document
        elif choice == "6":
            print("\n--- ADD DIGITAL DOCUMENT ---")
            title = input("Enter Document Title: ").strip()
            category = input("Enter Category: ").strip()
            author = input("Enter Author/Contributor: ").strip()
            file_path = input("Enter Local File Path (e.g. docs/cs/notes.pdf): ").strip()
            doc_format = input("Enter Format (PDF/XLSX/DOCX): ").strip() or "PDF"
            try:
                size_mb = float(input("Enter Size in MB: ").strip() or "1.5")
            except ValueError:
                size_mb = 1.5
            desc = input("Enter Brief Description: ").strip()

            new_doc, err = add_document(documents, doc_linked_list, op_stack,
                                        title, category, author, file_path, doc_format, size_mb, desc)
            if err:
                print(f"[ERROR] {err}")
            else:
                print(f"[SUCCESS] Document added successfully! ID: {new_doc['id']}")

        # 7. View & Register Members
        elif choice == "7":
            print("\n--- LIBRARY MEMBERS ---")
            print(f"{'ID':<6} {'Name':<22} {'Email':<28} {'Contact':<16} {'Type':<15}")
            print("-" * 90)
            for m in members:
                print(f"{m['id']:<6} {m['name'][:20]:<22} {m['email'][:26]:<28} {m['contact'][:14]:<16} {m['membership_type']:<15}")

            sub = input("\nRegister a new member? (y/n): ").strip().lower()
            if sub == "y":
                m_name = input("Enter Member Full Name: ").strip()
                m_email = input("Enter Email: ").strip()
                m_contact = input("Enter Phone Contact: ").strip()
                print("Membership Types: 1. Student | 2. Faculty | 3. Research Scholar")
                t_choice = input("Select Type (1/2/3): ").strip()
                t_map = {"1": "Student", "2": "Faculty", "3": "Research Scholar"}
                m_type = t_map.get(t_choice, "Student")

                new_m, err = register_member(members, m_name, m_email, m_contact, m_type)
                if err:
                    print(f"[ERROR] {err}")
                else:
                    print(f"[SUCCESS] Member registered! Assigned Member ID: {new_m['id']}")

        # 8. Issue a Book
        elif choice == "8":
            print("\n--- ISSUE A BOOK ---")
            try:
                b_id = int(input("Enter Book ID to issue: ").strip())
                m_id = int(input("Enter Member ID: ").strip())
            except ValueError:
                print("[ERROR] Book ID and Member ID must be valid integers.")
                continue

            rec, err = issue_book(books, members, issued_records, issue_linked_list, op_stack, b_id, m_id)
            if err:
                print(f"[ERROR] {err}")
                # Offer reservation if book is already issued
                sub_res = input("Would you like to add this member to the Reservation Queue for this book? (y/n): ").strip().lower()
                if sub_res == "y":
                    book = find_book_by_id(books, b_id)
                    member = find_member_by_id(members, m_id)
                    if book and member:
                        r_rec, r_err = reserve_book(res_queue, op_stack, b_id, book["title"], m_id, member["name"])
                        if r_err:
                            print(f"[ERROR] {r_err}")
                        else:
                            print(f"[SUCCESS] Reservation added: #{r_rec['reservation_id']} for {member['name']}.")
            else:
                print(f"[SUCCESS] Book issued successfully! Issue ID: {rec['issue_id']}, Due Date: {rec['due_date']}")

        # 9. Return an Issued Book
        elif choice == "9":
            print("\n--- RETURN AN ISSUED BOOK ---")
            try:
                b_id = int(input("Enter Book ID being returned: ").strip())
            except ValueError:
                print("[ERROR] Invalid Book ID.")
                continue

            rec, next_res = return_book(books, issued_records, issue_linked_list, res_queue, op_stack, b_id)
            if not rec:
                print(f"[ERROR] Could not return book. {next_res}")
            else:
                print(f"[SUCCESS] Book ID {b_id} successfully marked as Returned and Available.")
                if next_res:
                    print("\n[NOTIFICATION - RESERVATION QUEUE]")
                    print(f"*** ALERT: Book '{next_res.get('book_title')}' has a waiting member! ***")
                    print(f"Next in FIFO Queue: {next_res.get('member_name')} (Member ID {next_res.get('member_id')})")
                    print("This member has been dequeued and notified for immediate issuance.")

        # 10. Manage Reservation Queue
        elif choice == "10":
            print("\n--- RESERVATION WAITING QUEUE (FIFO) ---")
            res_queue.display()
            print(f"Total Pending Reservations: {res_queue.size()}")

            if not res_queue.is_empty():
                sub_act = input("Options: (p) Peek Next, (d) Dequeue Next, (c) Cancel Specific ID, (Enter) Back: ").strip().lower()
                if sub_act == "p":
                    top = res_queue.peek()
                    print(f"Front of Queue: Reservation #{top.get('reservation_id')} - {top.get('member_name')} for '{top.get('book_title')}'")
                elif sub_act == "d":
                    served = res_queue.dequeue()
                    print(f"Processed / Removed: Reservation #{served.get('reservation_id')} ({served.get('member_name')})")
                elif sub_act == "c":
                    try:
                        rid = int(input("Enter Reservation ID to cancel: ").strip())
                        cancelled = res_queue.remove_by_id(rid)
                        if cancelled:
                            print(f"[SUCCESS] Reservation #{rid} cancelled.")
                        else:
                            print(f"[ERROR] Reservation #{rid} not found.")
                    except ValueError:
                        print("[ERROR] Invalid ID.")

        # 11. Search Books
        elif choice == "11":
            print("\n--- SEARCH BOOKS (LINEAR & BINARY SEARCH) ---")
            print("1. Linear Search by Title")
            print("2. Linear Search by Author")
            print("3. Linear Search by Category")
            print("4. Linear Search by ISBN")
            print("5. Binary Search by Book ID (Requires Sorted Order)")
            s_choice = input("Select Search Method (1-5): ").strip()

            if s_choice in ["1", "2", "3", "4"]:
                field_map = {"1": "title", "2": "author", "3": "category", "4": "isbn"}
                field = field_map[s_choice]
                q = input(f"Enter search query for {field}: ").strip()
                matches, comparisons = linear_search_books(books, q, field=field)
                print(f"\n[LINEAR SEARCH RESULTS] ({comparisons} total comparisons performed)")
                if matches:
                    for m in matches:
                        print(f"• ID {m['id']}: '{m['title']}' by {m['author']} [{m['category']}] - {m['status']}")
                else:
                    print("No matching books found.")

            elif s_choice == "5":
                try:
                    target_id = int(input("Enter Book ID to search: ").strip())
                except ValueError:
                    print("[ERROR] Book ID must be an integer.")
                    continue

                sorted_by_id, _, _ = bubble_sort_books(books, key="id")
                found, steps, comparisons = binary_search_books_by_id(sorted_by_id, target_id)

                print("\n[BINARY SEARCH EXECUTION STEPS]")
                for step in steps:
                    print(f"  {step}")
                if found:
                    print(f"\nResult: Book Found! '{found['title']}' by {found['author']} [{found['status']}]")
                else:
                    print(f"\nResult: Book ID {target_id} not in catalogue.")

        # 12. Sort Books
        elif choice == "12":
            print("\n--- SORT BOOKS (BUBBLE & INSERTION SORT) ---")
            print("1. Bubble Sort by Title (Alphabetical)")
            print("2. Bubble Sort by Publication Year (Chronological)")
            print("3. Insertion Sort by Author (Alphabetical)")
            print("4. Insertion Sort by Category")
            sort_opt = input("Select Sort Algorithm & Key (1-4): ").strip()

            if sort_opt == "1":
                sorted_res, swaps, comps = bubble_sort_books(books, key="title")
                print(f"\n[BUBBLE SORT BY TITLE] (Total Swaps: {swaps}, Comparisons: {comps})")
                for i, b in enumerate(sorted_res[:10], 1):
                    print(f"{i:2d}. {b['title']} (by {b['author']})")
                print(f"... and {len(sorted_res) - 10} more books.")

            elif sort_opt == "2":
                sorted_res, swaps, comps = bubble_sort_books(books, key="year")
                print(f"\n[BUBBLE SORT BY YEAR] (Total Swaps: {swaps}, Comparisons: {comps})")
                for i, b in enumerate(sorted_res[:10], 1):
                    print(f"{i:2d}. [{b['year']}] {b['title']}")
                print(f"... and {len(sorted_res) - 10} more books.")

            elif sort_opt == "3":
                sorted_res, shifts, comps = insertion_sort_books(books, key="author")
                print(f"\n[INSERTION SORT BY AUTHOR] (Total Shifts: {shifts}, Comparisons: {comps})")
                for i, b in enumerate(sorted_res[:10], 1):
                    print(f"{i:2d}. {b['author']} -> '{b['title']}'")
                print(f"... and {len(sorted_res) - 10} more books.")

            elif sort_opt == "4":
                sorted_res, shifts, comps = insertion_sort_books(books, key="category")
                print(f"\n[INSERTION SORT BY CATEGORY] (Total Shifts: {shifts}, Comparisons: {comps})")
                for i, b in enumerate(sorted_res[:10], 1):
                    print(f"{i:2d}. [{b['category']}] '{b['title']}'")
                print(f"... and {len(sorted_res) - 10} more books.")

        # 13. Linked List Operations
        elif choice == "13":
            print("\n--- SINGLY LINKED LIST OF ACTIVE ISSUES ---")
            issue_linked_list.display()
            print(f"Total Nodes: {issue_linked_list.size()}")

            print("\nLinked List Operations: 1. Search by Issue ID | 2. Traversal List")
            ll_act = input("Select (1-2, or Enter to return): ").strip()
            if ll_act == "1":
                try:
                    s_id = int(input("Enter Issue ID: ").strip())
                    node_data = issue_linked_list.search_by_id(s_id, id_key="issue_id")
                    if node_data:
                        print(f"Found in Linked List: Issue #{node_data['issue_id']} - '{node_data['book_title']}' to {node_data['member_name']}")
                    else:
                        print("Issue ID not found in Linked List.")
                except ValueError:
                    print("Invalid ID.")
            elif ll_act == "2":
                for rec in issue_linked_list.to_list():
                    print(f"• [Issue #{rec.get('issue_id')}] '{rec.get('book_title')}' -> {rec.get('member_name')}")

        # 14. Stack Operations & Undo
        elif choice == "14":
            print("\n--- RECENT OPERATIONS STACK (LIFO) & UNDO ---")
            op_stack.display()
            print(f"Stack Depth: {op_stack.size()}")

            sub_stk = input("\nPerform UNDO of last operation? (y/n): ").strip().lower()
            if sub_stk == "y":
                ok, msg = undo_last_operation(op_stack, books, documents, issued_records,
                                              book_bst, issue_linked_list, doc_linked_list, res_queue)
                if ok:
                    print(f"[UNDO SUCCESS] {msg}")
                else:
                    print(f"[UNDO FAILED] {msg}")

        # 15. Binary Search Tree
        elif choice == "15":
            print("\n--- BINARY SEARCH TREE (BST) FOR BOOK IDS ---")
            print(f"BST Total Nodes: {book_bst.size()}")
            print("\n1. Inorder Traversal (Ascending Sorted Keys)")
            print("2. Preorder Traversal")
            print("3. Postorder Traversal")
            print("4. Search Book by ID in BST")
            print("5. Delete Book ID from BST")
            print("6. Show ASCII Tree Hierarchy")
            bst_opt = input("Select BST Operation (1-6): ").strip()

            if bst_opt == "1":
                inorder_keys = [b["id"] if isinstance(b, dict) else b for b in book_bst.inorder()]
                print(f"\nInorder Traversal (Sorted Book IDs):\n{inorder_keys}")
            elif bst_opt == "2":
                print(f"\nPreorder Traversal:\n{book_bst.preorder()}")
            elif bst_opt == "3":
                print(f"\nPostorder Traversal:\n{book_bst.postorder()}")
            elif bst_opt == "4":
                try:
                    s_id = int(input("Enter Book ID to search in BST: ").strip())
                    found, comps = book_bst.search(s_id)
                    if found:
                        print(f"[BST SEARCH SUCCESS] Book ID {s_id} found in {comps} tree comparisons!")
                        print(f"Title: {found.get('title')}, Author: {found.get('author')}")
                    else:
                        print(f"[BST SEARCH] Book ID {s_id} not found ({comps} comparisons).")
                except ValueError:
                    print("Invalid ID.")
            elif bst_opt == "5":
                try:
                    d_id = int(input("Enter Book ID to delete from BST: ").strip())
                    deleted = book_bst.delete(d_id)
                    if deleted:
                        print(f"[SUCCESS] Book ID {d_id} removed from BST.")
                    else:
                        print(f"[ERROR] Book ID {d_id} not found in BST.")
                except ValueError:
                    print("Invalid ID.")
            elif bst_opt == "6":
                print("\n[BST ASCII VISUALIZATION]")
                print(book_bst.get_ascii_tree())

        # 16. Library Sections Graph & Traversals
        elif choice == "16":
            print("\n--- LIBRARY SECTIONS & AISLE GRAPH ---")
            lib_graph.display_graph()
            print("\nAvailable Sections:")
            secs = lib_graph.get_sections()
            for idx, s in enumerate(secs, 1):
                print(f"  {idx}. {s}")

            print("\nTraversals: 1. BFS (Breadth-First) | 2. DFS (Depth-First) | 3. Shortest Path")
            g_opt = input("Select Option (1-3): ").strip()

            if g_opt in ["1", "2"]:
                start_sec = input("Enter start section name (e.g. Computer Science): ").strip()
                if start_sec not in secs:
                    print(f"Invalid section name. Choose from: {secs}")
                    continue

                if g_opt == "1":
                    order = lib_graph.bfs(start_sec)
                    print(f"\n[BFS LEVEL-BY-LEVEL VISITATION ORDER starting from '{start_sec}']")
                    print(" -> ".join(order))
                else:
                    order = lib_graph.dfs(start_sec)
                    print(f"\n[DFS DEPTH-FIRST VISITATION ORDER starting from '{start_sec}']")
                    print(" -> ".join(order))

            elif g_opt == "3":
                s_from = input("Enter starting section: ").strip()
                s_to = input("Enter destination section: ").strip()
                path = lib_graph.find_path(s_from, s_to)
                if path:
                    print(f"\nShortest Path ({len(path)-1} transitions):")
                    print(" -> ".join(path))
                else:
                    print(f"No path found between '{s_from}' and '{s_to}'.")

        # 17. Dashboard Summary Metrics
        elif choice == "17":
            stats = get_dashboard_metrics(books, documents, members, issued_records, res_queue)
            print("\n" + "=" * 45)
            print("         LIBRARY DASHBOARD METRICS")
            print("=" * 45)
            print(f"• Total Books in Catalogue:      {stats['total_books']}")
            print(f"• Available Books:               {stats['available_books']}")
            print(f"• Currently Issued Books:        {stats['issued_books']}")
            print(f"• Total Digital Documents:       {stats['total_documents']}")
            print(f"• Registered Members:            {stats['total_members']}")
            print(f"• Pending Book Reservations:     {stats['pending_reservations']}")
            print("=" * 45)

        # 18. Exit
        elif choice == "18":
            print("\nThank you for using Digital Library & Document Management System.")
            print("Exiting application. Goodbye!")
            sys.exit(0)

        else:
            print("[ERROR] Invalid choice. Please enter a number between 1 and 18.")


if __name__ == "__main__":
    main()
