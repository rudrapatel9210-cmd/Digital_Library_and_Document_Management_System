"""
Core Library Management Functions for Digital Library System.
Connects lists, linked lists, stack, queue, and BST with domain logic.

Student: PATEL RUDRAKUMAR BRIJESHBHAI (ADT26COMM0728)
"""

from datetime import datetime, timedelta


# ==============================================================================
# BOOK MANAGEMENT FUNCTIONS
# ==============================================================================

def get_next_book_id(books_list):
    """Generate the next unique integer Book ID."""
    if not books_list:
        return 101
    return max(b["id"] for b in books_list) + 1


def find_book_by_id(books_list, book_id):
    """Find a book dictionary by its unique ID."""
    try:
        book_id = int(book_id)
    except ValueError:
        return None
    for b in books_list:
        if b["id"] == book_id:
            return b
    return None


def find_book_by_isbn(books_list, isbn):
    """Find a book dictionary by its ISBN."""
    clean_isbn = str(isbn).strip().lower()
    for b in books_list:
        if b["isbn"].strip().lower() == clean_isbn:
            return b
    return None


def add_book(books_list, bst, stack, title, author, category, isbn, year, pages=100, rack="A-01", book_id=None):
    """
    Add a new book to the catalogue, indexing it in the BST and recording in the Stack.
    Validates duplicate ISBN and Book ID.
    
    :return: (new_book_dict_or_None, error_message_or_None)
    """
    if not title.strip() or not author.strip() or not isbn.strip():
        return None, "Title, author, and ISBN cannot be empty."

    # Duplicate ISBN check
    if find_book_by_isbn(books_list, isbn):
        return None, f"A book with ISBN '{isbn}' already exists."

    if book_id is None:
        book_id = get_next_book_id(books_list)
    else:
        if find_book_by_id(books_list, book_id):
            return None, f"A book with ID {book_id} already exists."

    new_book = {
        "id": book_id,
        "title": title.strip(),
        "author": author.strip(),
        "category": category.strip(),
        "isbn": isbn.strip(),
        "year": int(year),
        "pages": int(pages),
        "rack": rack.strip(),
        "status": "Available"
    }

    books_list.append(new_book)
    if bst:
        bst.insert(book_id, new_book)

    if stack:
        stack.push({
            "action": "ADD_BOOK",
            "details": f"Added book '{title}' (ID {book_id})",
            "book_id": book_id,
            "book_data": new_book
        })

    return new_book, None


def update_book(books_list, bst, book_id, title=None, author=None, category=None, year=None, rack=None):
    """Update details of an existing book."""
    book = find_book_by_id(books_list, book_id)
    if not book:
        return None, f"Book with ID {book_id} not found."

    if title:
        book["title"] = title.strip()
    if author:
        book["author"] = author.strip()
    if category:
        book["category"] = category.strip()
    if year:
        book["year"] = int(year)
    if rack:
        book["rack"] = rack.strip()

    if bst:
        bst.insert(book_id, book)

    return book, None


def delete_book(books_list, bst, stack, book_id):
    """
    Delete a book from the catalogue and BST.
    Prevents deletion if the book is currently issued.
    """
    book = find_book_by_id(books_list, book_id)
    if not book:
        return False, f"Book ID {book_id} not found."

    if book["status"] == "Issued":
        return False, f"Cannot delete book ID {book_id} because it is currently ISSUED to a member."

    books_list.remove(book)
    if bst:
        bst.delete(book_id)

    if stack:
        stack.push({
            "action": "DELETE_BOOK",
            "details": f"Deleted book '{book['title']}' (ID {book_id})",
            "book_id": book_id,
            "book_data": book
        })

    return True, None


# ==============================================================================
# DIGITAL DOCUMENT FUNCTIONS
# ==============================================================================

def get_next_doc_id(docs_list):
    """Generate next unique document ID."""
    if not docs_list:
        return 501
    return max(d["id"] for d in docs_list) + 1


def add_document(docs_list, doc_linked_list, stack, title, category, author, file_path, doc_format="PDF", size_mb=1.0, description=""):
    """
    Add a new digital document record.
    Inserts into both master list and singly linked list, and records in stack.
    """
    if not title.strip() or not author.strip():
        return None, "Document title and author cannot be empty."

    doc_id = get_next_doc_id(docs_list)
    new_doc = {
        "id": doc_id,
        "title": title.strip(),
        "category": category.strip(),
        "author": author.strip(),
        "file_path": file_path.strip(),
        "format": doc_format.upper().strip(),
        "size_mb": float(size_mb),
        "upload_date": datetime.now().strftime("%Y-%m-%d"),
        "description": description.strip()
    }

    docs_list.append(new_doc)
    if doc_linked_list:
        doc_linked_list.append(new_doc)

    if stack:
        stack.push({
            "action": "ADD_DOC",
            "details": f"Added document '{title}' (ID {doc_id})",
            "doc_id": doc_id,
            "doc_data": new_doc
        })

    return new_doc, None


def delete_document(docs_list, doc_linked_list, stack, doc_id):
    """Delete a digital document record from both list and linked list."""
    target_doc = None
    for d in docs_list:
        if d["id"] == doc_id:
            target_doc = d
            break

    if not target_doc:
        return False, f"Document ID {doc_id} not found."

    docs_list.remove(target_doc)
    if doc_linked_list:
        doc_linked_list.delete_by_id(doc_id, id_key="id")

    if stack:
        stack.push({
            "action": "DELETE_DOC",
            "details": f"Deleted document '{target_doc['title']}' (ID {doc_id})",
            "doc_id": doc_id,
            "doc_data": target_doc
        })

    return True, None


# ==============================================================================
# MEMBER MANAGEMENT FUNCTIONS
# ==============================================================================

def get_next_member_id(members_list):
    """Generate next unique member ID."""
    if not members_list:
        return 1001
    return max(m["id"] for m in members_list) + 1


def find_member_by_id(members_list, member_id):
    """Find member by ID."""
    try:
        member_id = int(member_id)
    except ValueError:
        return None
    for m in members_list:
        if m["id"] == member_id:
            return m
    return None


def register_member(members_list, name, email, contact, membership_type="Student"):
    """Register a new library member."""
    if not name.strip() or not email.strip():
        return None, "Member name and email cannot be empty."

    member_id = get_next_member_id(members_list)
    new_member = {
        "id": member_id,
        "name": name.strip(),
        "email": email.strip(),
        "contact": contact.strip(),
        "membership_type": membership_type.strip()
    }
    members_list.append(new_member)
    return new_member, None


# ==============================================================================
# ISSUE, RETURN, AND RESERVATION (QUEUE & STACK)
# ==============================================================================

def get_next_issue_id(issued_records):
    """Generate next unique issue transaction ID."""
    if not issued_records:
        return 201
    return max(r["issue_id"] for r in issued_records) + 1


def issue_book(books_list, members_list, issued_records, issue_linked_list, stack, book_id, member_id, days=14):
    """
    Issue an available book to a registered member.
    Updates book status to 'Issued', adds record to linked list, and logs action to stack.
    """
    book = find_book_by_id(books_list, book_id)
    if not book:
        return None, f"Book ID {book_id} not found."

    if book["status"] == "Issued":
        return None, f"Book '{book['title']}' is ALREADY ISSUED. Consider adding a reservation."

    member = find_member_by_id(members_list, member_id)
    if not member:
        return None, f"Member ID {member_id} not found."

    issue_date = datetime.now()
    due_date = issue_date + timedelta(days=days)

    issue_id = get_next_issue_id(issued_records)
    record = {
        "issue_id": issue_id,
        "book_id": book["id"],
        "book_title": book["title"],
        "member_id": member["id"],
        "member_name": member["name"],
        "issue_date": issue_date.strftime("%Y-%m-%d"),
        "due_date": due_date.strftime("%Y-%m-%d"),
        "status": "Active"
    }

    # Mutate book status
    book["status"] = "Issued"
    issued_records.append(record)

    if issue_linked_list:
        issue_linked_list.append(record)

    if stack:
        stack.push({
            "action": "ISSUE_BOOK",
            "details": f"Issued '{book['title']}' to {member['name']}",
            "issue_id": issue_id,
            "book_id": book["id"],
            "member_id": member["id"],
            "record": record
        })

    return record, None


def return_book(books_list, issued_records, issue_linked_list, reservation_queue, stack, book_id):
    """
    Return an issued book.
    Updates book status to 'Available'.
    Checks FIFO Reservation Queue: if members are waiting, dequeues the next member for notification!
    """
    book = find_book_by_id(books_list, book_id)
    if not book:
        return None, f"Book ID {book_id} not found."

    # Find the active issue record
    active_issue = None
    for rec in issued_records:
        if rec["book_id"] == book_id and rec["status"] == "Active":
            active_issue = rec
            break

    if not active_issue:
        return None, f"No active issue record found for Book ID {book_id} ('{book['title']}')."

    # Update issue record and book status
    active_issue["status"] = "Returned"
    book["status"] = "Available"

    if issue_linked_list:
        issue_linked_list.delete_by_id(active_issue["issue_id"], id_key="issue_id")

    # Check Reservation Queue (FIFO)
    next_reservation = None
    if reservation_queue and not reservation_queue.is_empty():
        next_reservation = reservation_queue.dequeue_for_book(book_id)

    if stack:
        stack.push({
            "action": "RETURN_BOOK",
            "details": f"Returned '{book['title']}' (ID {book_id})",
            "issue_id": active_issue["issue_id"],
            "book_id": book_id,
            "record": active_issue,
            "next_reservation": next_reservation
        })

    return active_issue, next_reservation


def reserve_book(reservation_queue, stack, book_id, book_title, member_id, member_name):
    """
    Add a member to the FIFO reservation queue when a book is unavailable.
    """
    if reservation_queue is None:
        return None, "Reservation queue not initialized."

    next_id = 301
    all_res = reservation_queue.get_all()
    if all_res:
        next_id = max(r.get("reservation_id", 300) for r in all_res) + 1

    res_record = {
        "reservation_id": next_id,
        "book_id": book_id,
        "book_title": book_title,
        "member_id": member_id,
        "member_name": member_name,
        "request_date": datetime.now().strftime("%Y-%m-%d")
    }

    reservation_queue.enqueue(res_record)

    if stack:
        stack.push({
            "action": "RESERVE_BOOK",
            "details": f"Reservation #{next_id}: {member_name} reserved '{book_title}'",
            "reservation": res_record
        })

    return res_record, None


# ==============================================================================
# UNDO OPERATION (STACK POP)
# ==============================================================================

def undo_last_operation(stack, books_list, docs_list, issued_records, bst, issue_linked_list, doc_linked_list, reservation_queue):
    """
    Pops the most recent action from the stack and reverts it cleanly.
    Returns (success_boolean, message).
    """
    if stack is None or stack.is_empty():
        return False, "No operations to undo."

    last_op = stack.pop()
    action = last_op.get("action")

    if action == "ADD_BOOK":
        book_id = last_op.get("book_id")
        book = find_book_by_id(books_list, book_id)
        if book:
            books_list.remove(book)
            if bst:
                bst.delete(book_id)
            return True, f"Undo successful: Removed added book '{book['title']}' (ID {book_id})."

    elif action == "DELETE_BOOK":
        book_data = last_op.get("book_data")
        if book_data:
            books_list.append(book_data)
            if bst:
                bst.insert(book_data["id"], book_data)
            return True, f"Undo successful: Restored deleted book '{book_data['title']}' (ID {book_data['id']})."

    elif action == "ISSUE_BOOK":
        issue_id = last_op.get("issue_id")
        book_id = last_op.get("book_id")
        book = find_book_by_id(books_list, book_id)
        if book:
            book["status"] = "Available"
        # Remove issue record
        for rec in list(issued_records):
            if rec.get("issue_id") == issue_id:
                issued_records.remove(rec)
                break
        if issue_linked_list:
            issue_linked_list.delete_by_id(issue_id, id_key="issue_id")
        return True, f"Undo successful: Cancelled book issue (Issue ID {issue_id}). Book marked Available."

    elif action == "RETURN_BOOK":
        record = last_op.get("record")
        book_id = last_op.get("book_id")
        book = find_book_by_id(books_list, book_id)
        if book:
            book["status"] = "Issued"
        if record:
            record["status"] = "Active"
            if record not in issued_records:
                issued_records.append(record)
            if issue_linked_list:
                issue_linked_list.append(record)
        # If a reservation was popped on return, put it back into queue
        next_res = last_op.get("next_reservation")
        if next_res and reservation_queue:
            reservation_queue.enqueue(next_res)
        return True, f"Undo successful: Restored book issue (Book ID {book_id} marked as Issued)."

    elif action == "ADD_DOC":
        doc_id = last_op.get("doc_id")
        for d in list(docs_list):
            if d.get("id") == doc_id:
                docs_list.remove(d)
                break
        if doc_linked_list:
            doc_linked_list.delete_by_id(doc_id, id_key="id")
        return True, f"Undo successful: Removed added document ID {doc_id}."

    elif action == "DELETE_DOC":
        doc_data = last_op.get("doc_data")
        if doc_data:
            docs_list.append(doc_data)
            if doc_linked_list:
                doc_linked_list.append(doc_data)
            return True, f"Undo successful: Restored deleted document '{doc_data['title']}'."

    elif action == "RESERVE_BOOK":
        res = last_op.get("reservation")
        if res and reservation_queue:
            reservation_queue.remove_by_id(res.get("reservation_id"))
            return True, f"Undo successful: Cancelled reservation #{res.get('reservation_id')}."

    return False, f"Undo not supported for action '{action}'."


# ==============================================================================
# DASHBOARD METRICS SUMMARY
# ==============================================================================

def get_dashboard_metrics(books_list, docs_list, members_list, issued_records, reservation_queue):
    """Calculate and return key library metrics for Dashboard."""
    total_books = len(books_list)
    issued_count = sum(1 for b in books_list if b.get("status") == "Issued")
    available_count = total_books - issued_count
    total_docs = len(docs_list)
    total_members = len(members_list)
    pending_reservations = reservation_queue.size() if reservation_queue else 0

    return {
        "total_books": total_books,
        "available_books": available_count,
        "issued_books": issued_count,
        "total_documents": total_docs,
        "total_members": total_members,
        "pending_reservations": pending_reservations
    }
