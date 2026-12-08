"""
Digital Library & Document Management System - Tkinter Graphical User Interface (GUI).
A comprehensive, modern desktop application demonstrating manual data structures:
List, Linked List, Stack (LIFO & Undo), Queue (FIFO Reservations),
Binary Search Tree (BST), Graph (BFS & DFS), Linear Search, Binary Search,
Bubble Sort, and Insertion Sort.

Student: PATEL RUDRAKUMAR BRIJESHBHAI
Roll Number: ADT26COMM0728
Project Title: Digital Library & Document Management System
Course: Data Structures and Algorithms Mini Project
"""

import math
import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

# Import sample data
from data.sample_data import (
    books,
    documents,
    members,
    issued_records,
    sample_reservations,
    library_categories,
    category_connections
)

# Import manual data structures
from structure.stack import LibraryStack
from structure.queue import ReservationQueue
from structure.linked_list import DocumentLinkedList
from structure.binary_search_tree import BinarySearchTree
from structure.graph import LibraryGraph

# Import search, sort, and library domain functions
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


# ==============================================================================
# GLOBAL DATA STRUCTURE INITIALIZATION
# ==============================================================================

op_stack = LibraryStack()
res_queue = ReservationQueue()
issue_linked_list = DocumentLinkedList()
doc_linked_list = DocumentLinkedList()
book_bst = BinarySearchTree()
lib_graph = LibraryGraph()


def initialize_all_structures():
    """Load sample data into manual data structure instances."""
    global op_stack, res_queue, issue_linked_list, doc_linked_list, book_bst, lib_graph

    op_stack.clear()

    # Queue
    res_queue = ReservationQueue()
    for r in sample_reservations:
        res_queue.enqueue(r)

    # Linked Lists
    issue_linked_list = DocumentLinkedList()
    for rec in issued_records:
        if rec.get("status") == "Active":
            issue_linked_list.append(rec)

    doc_linked_list = DocumentLinkedList()
    for doc in documents:
        doc_linked_list.append(doc)

    # BST
    book_bst = BinarySearchTree()
    for b in books:
        book_bst.insert(b["id"], b)

    # Graph
    lib_graph = LibraryGraph()
    for cat in library_categories:
        lib_graph.add_section(cat)
    for c1, c2 in category_connections:
        lib_graph.add_connection(c1, c2)


initialize_all_structures()


# ==============================================================================
# MAIN GUI WINDOW SETUP
# ==============================================================================

root = tk.Tk()
root.title("Digital Library & Document Management System | ADT26COMM0728")
root.geometry("1280x820")
root.minsize(1050, 700)
root.configure(bg="#f8fafc")

# ttk styling
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    rowheight=28,
    font=("Segoe UI", 9),
    background="white",
    fieldbackground="white"
)
style.configure(
    "Treeview.Heading",
    font=("Segoe UI", 10, "bold"),
    background="#e2e8f0",
    foreground="#1e293b"
)
style.map("Treeview", background=[("selected", "#2563eb")], foreground=[("selected", "white")])

style.configure(
    "TNotebook.Tab",
    padding=[14, 7],
    font=("Segoe UI", 9, "bold")
)


# ==============================================================================
# HEADER BANNER
# ==============================================================================

header_frame = tk.Frame(root, bg="#0f172a", height=85)
header_frame.pack(fill="x")
header_frame.pack_propagate(False)

title_lbl = tk.Label(
    header_frame,
    text="📚 DIGITAL LIBRARY & DOCUMENT MANAGEMENT SYSTEM",
    font=("Segoe UI", 18, "bold"),
    fg="#f8fafc",
    bg="#0f172a"
)
title_lbl.pack(anchor="w", padx=25, pady=(12, 0))

sub_lbl = tk.Label(
    header_frame,
    text="Student: PATEL RUDRAKUMAR BRIJESHBHAI | Roll No: ADT26COMM0728 | DSA Mini-Project",
    font=("Segoe UI", 10),
    fg="#94a3b8",
    bg="#0f172a"
)
sub_lbl.pack(anchor="w", padx=27, pady=(2, 0))


# ==============================================================================
# DASHBOARD METRICS CARDS
# ==============================================================================

cards_frame = tk.Frame(root, bg="#f8fafc")
cards_frame.pack(fill="x", padx=20, pady=(12, 8))

card_labels = {}


def create_kpi_card(parent, title, key, accent_color):
    card = tk.Frame(parent, bg="white", bd=1, relief="solid", highlightthickness=0)
    card.pack(side="left", expand=True, fill="both", padx=6)

    # Accent top border
    accent_bar = tk.Frame(card, bg=accent_color, height=4)
    accent_bar.pack(fill="x")

    t_lbl = tk.Label(card, text=title.upper(), font=("Segoe UI", 8, "bold"), bg="white", fg="#64748b")
    t_lbl.pack(anchor="w", padx=12, pady=(8, 0))

    val_lbl = tk.Label(card, text="0", font=("Segoe UI", 18, "bold"), bg="white", fg="#0f172a")
    val_lbl.pack(anchor="w", padx=12, pady=(0, 8))

    card_labels[key] = val_lbl


create_kpi_card(cards_frame, "Total Books", "total_books", "#3b82f6")
create_kpi_card(cards_frame, "Available Books", "available_books", "#10b981")
create_kpi_card(cards_frame, "Issued Books", "issued_books", "#f59e0b")
create_kpi_card(cards_frame, "Digital Documents", "total_documents", "#8b5cf6")
create_kpi_card(cards_frame, "Library Members", "total_members", "#06b6d4")
create_kpi_card(cards_frame, "Pending Reservations", "pending_reservations", "#ef4444")


def update_dashboard_cards():
    stats = get_dashboard_metrics(books, documents, members, issued_records, res_queue)
    for k, v in stats.items():
        if k in card_labels:
            card_labels[k].config(text=str(v))


# ==============================================================================
# NOTEBOOK TABS
# ==============================================================================

notebook = ttk.Notebook(root)
notebook.pack(fill="both", expand=True, padx=20, pady=(4, 15))

tab_books = ttk.Frame(notebook)
tab_docs = ttk.Frame(notebook)
tab_members = ttk.Frame(notebook)
tab_issue = ttk.Frame(notebook)
tab_queue = ttk.Frame(notebook)
tab_search = ttk.Frame(notebook)
tab_linkedlist = ttk.Frame(notebook)
tab_stack = ttk.Frame(notebook)
tab_bst = ttk.Frame(notebook)
tab_graph = ttk.Frame(notebook)
tab_reports = ttk.Frame(notebook)

notebook.add(tab_books, text="📚 Books Catalogue")
notebook.add(tab_docs, text="📄 Digital Documents")
notebook.add(tab_members, text="👥 Members")
notebook.add(tab_issue, text="🔄 Issue & Return")
notebook.add(tab_queue, text="⏳ Reservation Queue (FIFO)")
notebook.add(tab_search, text="🔍 Search & Sort Hub")
notebook.add(tab_linkedlist, text="🔗 Linked List")
notebook.add(tab_stack, text="⏪ History & Undo (Stack)")
notebook.add(tab_bst, text="🌳 BST Index")
notebook.add(tab_graph, text="🕸️ Library Graph")
notebook.add(tab_reports, text="📊 Reports")


# ==============================================================================
# TAB 1: BOOKS CATALOGUE
# ==============================================================================

# Search toolbar
b_toolbar = tk.Frame(tab_books, bg="#f8fafc")
b_toolbar.pack(fill="x", padx=10, pady=8)

tk.Label(b_toolbar, text="Filter Books:", font=("Segoe UI", 9, "bold"), bg="#f8fafc").pack(side="left", padx=(0, 6))
b_search_var = tk.StringVar()
b_search_entry = ttk.Entry(b_toolbar, textvariable=b_search_var, width=28)
b_search_entry.pack(side="left", padx=4)

tk.Label(b_toolbar, text="In Field:", font=("Segoe UI", 9), bg="#f8fafc").pack(side="left", padx=(8, 4))
b_field_var = tk.StringVar(value="title")
b_field_combo = ttk.Combobox(b_toolbar, textvariable=b_field_var, values=["title", "author", "category", "isbn", "id"], width=12, state="readonly")
b_field_combo.pack(side="left", padx=4)

# Table
b_cols = ("ID", "Title", "Author", "Category", "ISBN", "Year", "Pages", "Rack", "Status")
books_tree = ttk.Treeview(tab_books, columns=b_cols, show="headings", height=14)

for col in b_cols:
    books_tree.heading(col, text=col)
books_tree.column("ID", width=55, anchor="center")
books_tree.column("Title", width=260)
books_tree.column("Author", width=160)
books_tree.column("Category", width=140)
books_tree.column("ISBN", width=130)
books_tree.column("Year", width=65, anchor="center")
books_tree.column("Pages", width=65, anchor="center")
books_tree.column("Rack", width=80, anchor="center")
books_tree.column("Status", width=90, anchor="center")

b_scroll = ttk.Scrollbar(tab_books, orient="vertical", command=books_tree.yview)
books_tree.configure(yscrollcommand=b_scroll.set)

books_tree.pack(fill="both", expand=True, padx=(10, 0), pady=(0, 8), side="left")
b_scroll.pack(fill="y", side="left", padx=(0, 10), pady=(0, 8))

books_tree.tag_configure("available", foreground="#059669")
books_tree.tag_configure("issued", foreground="#d97706")


def refresh_books_table(filter_text=None, field="title"):
    books_tree.delete(*books_tree.get_children())
    for b in books:
        if filter_text:
            val = str(b.get(field, "")).lower()
            if filter_text.lower() not in val:
                continue

        tag = "available" if b["status"] == "Available" else "issued"
        books_tree.insert("", "end", values=(
            b["id"], b["title"], b["author"], b["category"],
            b["isbn"], b["year"], b["pages"], b["rack"], b["status"]
        ), tags=(tag,))
    update_dashboard_cards()


b_search_var.trace_add("write", lambda *args: refresh_books_table(b_search_var.get(), b_field_var.get()))
b_field_combo.bind("<<ComboboxSelected>>", lambda e: refresh_books_table(b_search_var.get(), b_field_var.get()))


def gui_add_book():
    add_win = tk.Toplevel(root)
    add_win.title("Add New Book")
    add_win.geometry("450x420")
    add_win.configure(bg="#f8fafc")
    add_win.transient(root)
    add_win.grab_set()

    fields = [
        ("Book Title*:", "title"),
        ("Author*:", "author"),
        ("Category*:", "category"),
        ("ISBN*:", "isbn"),
        ("Publication Year*:", "year"),
        ("Pages:", "pages"),
        ("Rack/Shelf Location:", "rack")
    ]
    entries = {}

    for idx, (label_text, key) in enumerate(fields):
        tk.Label(add_win, text=label_text, font=("Segoe UI", 9, "bold"), bg="#f8fafc").grid(row=idx, column=0, padx=15, pady=6, sticky="w")
        ent = ttk.Entry(add_win, width=32)
        ent.grid(row=idx, column=1, padx=15, pady=6, sticky="e")
        entries[key] = ent

    # Pre-fills
    entries["category"].insert(0, "Computer Science")
    entries["year"].insert(0, "2024")
    entries["pages"].insert(0, "450")
    entries["rack"].insert(0, "CS-05-A")

    def save_action():
        t = entries["title"].get().strip()
        a = entries["author"].get().strip()
        c = entries["category"].get().strip()
        i = entries["isbn"].get().strip()
        y = entries["year"].get().strip()
        p = entries["pages"].get().strip() or "250"
        r = entries["rack"].get().strip() or "GEN-01"

        try:
            y_int = int(y)
            p_int = int(p)
        except ValueError:
            messagebox.showerror("Error", "Year and Pages must be numbers.", parent=add_win)
            return

        new_b, err = add_book(books, book_bst, op_stack, t, a, c, i, y_int, p_int, r)
        if err:
            messagebox.showerror("Validation Error", err, parent=add_win)
        else:
            messagebox.showinfo("Success", f"Book added successfully with ID {new_b['id']}!", parent=add_win)
            refresh_books_table()
            refresh_stack_table()
            refresh_bst_info()
            add_win.destroy()

    btn_f = tk.Frame(add_win, bg="#f8fafc")
    btn_f.grid(row=len(fields), column=0, columnspan=2, pady=18)
    ttk.Button(btn_f, text="Save Book", command=save_action).pack(side="left", padx=8)
    ttk.Button(btn_f, text="Cancel", command=add_win.destroy).pack(side="left", padx=8)


def gui_delete_book():
    selected = books_tree.selection()
    if not selected:
        messagebox.showwarning("Selection Required", "Please select a book to delete.")
        return

    item = books_tree.item(selected[0])
    b_id = item["values"][0]
    b_title = item["values"][1]

    if messagebox.askyesno("Confirm Deletion", f"Are you sure you want to delete Book ID {b_id}:\n'{b_title}'?"):
        success, err = delete_book(books, book_bst, op_stack, b_id)
        if success:
            messagebox.showinfo("Success", f"Book ID {b_id} deleted successfully.")
            refresh_books_table()
            refresh_stack_table()
            refresh_bst_info()
        else:
            messagebox.showerror("Cannot Delete", err)


# Buttons under Book Table
b_btn_frame = tk.Frame(tab_books, bg="#f8fafc")
b_btn_frame.pack(fill="x", padx=10, pady=(0, 10))

ttk.Button(b_btn_frame, text="➕ Add New Book", command=gui_add_book).pack(side="left", padx=4)
ttk.Button(b_btn_frame, text="🗑️ Delete Selected Book", command=gui_delete_book).pack(side="left", padx=4)
ttk.Button(b_btn_frame, text="🔄 Refresh Catalogue", command=refresh_books_table).pack(side="left", padx=4)


# ==============================================================================
# TAB 2: DIGITAL DOCUMENTS
# ==============================================================================

doc_cols = ("ID", "Title", "Category", "Author", "Local Path", "Format", "Size (MB)", "Upload Date")
docs_tree = ttk.Treeview(tab_docs, columns=doc_cols, show="headings", height=15)

for col in doc_cols:
    docs_tree.heading(col, text=col)
docs_tree.column("ID", width=60, anchor="center")
docs_tree.column("Title", width=280)
docs_tree.column("Category", width=140)
docs_tree.column("Author", width=150)
docs_tree.column("Local Path", width=200)
docs_tree.column("Format", width=70, anchor="center")
docs_tree.column("Size (MB)", width=75, anchor="center")
docs_tree.column("Upload Date", width=95, anchor="center")

doc_scroll = ttk.Scrollbar(tab_docs, orient="vertical", command=docs_tree.yview)
docs_tree.configure(yscrollcommand=doc_scroll.set)
docs_tree.pack(fill="both", expand=True, padx=(10, 0), pady=10, side="left")
doc_scroll.pack(fill="y", side="left", padx=(0, 10), pady=10)


def refresh_docs_table():
    docs_tree.delete(*docs_tree.get_children())
    for d in documents:
        docs_tree.insert("", "end", values=(
            d["id"], d["title"], d["category"], d["author"],
            d["file_path"], d["format"], d["size_mb"], d["upload_date"]
        ))
    update_dashboard_cards()


def gui_add_doc():
    add_w = tk.Toplevel(root)
    add_w.title("Add Digital Document Record")
    add_w.geometry("450x420")
    add_w.configure(bg="#f8fafc")
    add_w.transient(root)
    add_w.grab_set()

    fields = [
        ("Document Title*:", "title"),
        ("Category*:", "category"),
        ("Author / Contributor*:", "author"),
        ("Local File Path*:", "path"),
        ("Format (PDF/XLSX/DOCX):", "format"),
        ("Size in MB:", "size"),
        ("Description:", "desc")
    ]
    entries = {}

    for idx, (label_text, key) in enumerate(fields):
        tk.Label(add_w, text=label_text, font=("Segoe UI", 9, "bold"), bg="#f8fafc").grid(row=idx, column=0, padx=15, pady=6, sticky="w")
        ent = ttk.Entry(add_w, width=30)
        ent.grid(row=idx, column=1, padx=15, pady=6, sticky="e")
        entries[key] = ent

    entries["format"].insert(0, "PDF")
    entries["size"].insert(0, "3.5")
    entries["path"].insert(0, "docs/cs/sample_document.pdf")

    def save_doc():
        t = entries["title"].get().strip()
        c = entries["category"].get().strip()
        a = entries["author"].get().strip()
        p = entries["path"].get().strip()
        f = entries["format"].get().strip() or "PDF"
        s = entries["size"].get().strip() or "1.0"
        d = entries["desc"].get().strip()

        try:
            s_float = float(s)
        except ValueError:
            messagebox.showerror("Error", "Size must be a valid decimal number.", parent=add_w)
            return

        new_d, err = add_document(documents, doc_linked_list, op_stack, t, c, a, p, f, s_float, d)
        if err:
            messagebox.showerror("Error", err, parent=add_w)
        else:
            messagebox.showinfo("Success", f"Document recorded successfully with ID {new_d['id']}!", parent=add_w)
            refresh_docs_table()
            refresh_linked_list_view()
            refresh_stack_table()
            add_w.destroy()

    btn_f = tk.Frame(add_w, bg="#f8fafc")
    btn_f.grid(row=len(fields), column=0, columnspan=2, pady=18)
    ttk.Button(btn_f, text="Save Document", command=save_doc).pack(side="left", padx=8)
    ttk.Button(btn_f, text="Cancel", command=add_w.destroy).pack(side="left", padx=8)


def gui_delete_doc():
    sel = docs_tree.selection()
    if not sel:
        messagebox.showwarning("Select Document", "Please select a document to remove.")
        return
    d_id = docs_tree.item(sel[0])["values"][0]
    if messagebox.askyesno("Confirm", f"Delete Document Record #{d_id}?"):
        ok, err = delete_document(documents, doc_linked_list, op_stack, d_id)
        if ok:
            messagebox.showinfo("Success", f"Document #{d_id} removed.")
            refresh_docs_table()
            refresh_linked_list_view()
            refresh_stack_table()
        else:
            messagebox.showerror("Error", err)


d_btn_frame = tk.Frame(tab_docs, bg="#f8fafc")
d_btn_frame.pack(fill="x", padx=10, pady=(0, 10))
ttk.Button(d_btn_frame, text="➕ Add Digital Document", command=gui_add_doc).pack(side="left", padx=4)
ttk.Button(d_btn_frame, text="🗑️ Delete Document Record", command=gui_delete_doc).pack(side="left", padx=4)


# ==============================================================================
# TAB 3: MEMBERS MANAGEMENT
# ==============================================================================

m_cols = ("ID", "Name", "Email Address", "Phone / Contact", "Membership Type")
members_tree = ttk.Treeview(tab_members, columns=m_cols, show="headings", height=15)

for col in m_cols:
    members_tree.heading(col, text=col)
members_tree.column("ID", width=70, anchor="center")
members_tree.column("Name", width=220)
members_tree.column("Email Address", width=260)
members_tree.column("Phone / Contact", width=160)
members_tree.column("Membership Type", width=160, anchor="center")

m_scroll = ttk.Scrollbar(tab_members, orient="vertical", command=members_tree.yview)
members_tree.configure(yscrollcommand=m_scroll.set)
members_tree.pack(fill="both", expand=True, padx=(10, 0), pady=10, side="left")
m_scroll.pack(fill="y", side="left", padx=(0, 10), pady=10)


def refresh_members_table():
    members_tree.delete(*members_tree.get_children())
    for m in members:
        members_tree.insert("", "end", values=(
            m["id"], m["name"], m["email"], m["contact"], m["membership_type"]
        ))
    update_dashboard_cards()


def gui_register_member():
    m_win = tk.Toplevel(root)
    m_win.title("Register Library Member")
    m_win.geometry("420x340")
    m_win.configure(bg="#f8fafc")
    m_win.transient(root)
    m_win.grab_set()

    tk.Label(m_win, text="Full Name*:", font=("Segoe UI", 9, "bold"), bg="#f8fafc").pack(anchor="w", padx=20, pady=(12, 2))
    name_ent = ttk.Entry(m_win, width=35)
    name_ent.pack(padx=20, fill="x")

    tk.Label(m_win, text="Email Address*:", font=("Segoe UI", 9, "bold"), bg="#f8fafc").pack(anchor="w", padx=20, pady=(8, 2))
    email_ent = ttk.Entry(m_win, width=35)
    email_ent.pack(padx=20, fill="x")

    tk.Label(m_win, text="Contact / Phone:", font=("Segoe UI", 9, "bold"), bg="#f8fafc").pack(anchor="w", padx=20, pady=(8, 2))
    contact_ent = ttk.Entry(m_win, width=35)
    contact_ent.pack(padx=20, fill="x")

    tk.Label(m_win, text="Membership Type:", font=("Segoe UI", 9, "bold"), bg="#f8fafc").pack(anchor="w", padx=20, pady=(8, 2))
    type_cb = ttk.Combobox(m_win, values=["Student", "Faculty", "Research Scholar"], state="readonly", width=33)
    type_cb.set("Student")
    type_cb.pack(padx=20, fill="x")

    def save_member():
        n = name_ent.get().strip()
        e = email_ent.get().strip()
        c = contact_ent.get().strip() or "N/A"
        t = type_cb.get()

        new_m, err = register_member(members, n, e, c, t)
        if err:
            messagebox.showerror("Error", err, parent=m_win)
        else:
            messagebox.showinfo("Success", f"Member registered successfully! ID: {new_m['id']}", parent=m_win)
            refresh_members_table()
            m_win.destroy()

    btn_f = tk.Frame(m_win, bg="#f8fafc")
    btn_f.pack(pady=18)
    ttk.Button(btn_f, text="Register", command=save_member).pack(side="left", padx=8)
    ttk.Button(btn_f, text="Cancel", command=m_win.destroy).pack(side="left", padx=8)


m_btn_frame = tk.Frame(tab_members, bg="#f8fafc")
m_btn_frame.pack(fill="x", padx=10, pady=(0, 10))
ttk.Button(m_btn_frame, text="➕ Register New Member", command=gui_register_member).pack(side="left", padx=4)


# ==============================================================================
# TAB 4: ISSUE & RETURN MANAGEMENT
# ==============================================================================

issue_left_frame = tk.Frame(tab_issue, bg="#f8fafc", width=380)
issue_left_frame.pack(side="left", fill="y", padx=10, pady=10)
issue_left_frame.pack_propagate(False)

tk.Label(issue_left_frame, text="📖 Issue Available Book", font=("Segoe UI", 11, "bold"), bg="#f8fafc", fg="#1e293b").pack(anchor="w", pady=(0, 8))

tk.Label(issue_left_frame, text="Select Book ID / Title:", font=("Segoe UI", 9, "bold"), bg="#f8fafc").pack(anchor="w", pady=(4, 2))
issue_book_cb = ttk.Combobox(issue_left_frame, state="readonly", width=42)
issue_book_cb.pack(fill="x", pady=2)

tk.Label(issue_left_frame, text="Select Member ID / Name:", font=("Segoe UI", 9, "bold"), bg="#f8fafc").pack(anchor="w", pady=(8, 2))
issue_member_cb = ttk.Combobox(issue_left_frame, state="readonly", width=42)
issue_member_cb.pack(fill="x", pady=2)

tk.Label(issue_left_frame, text="Issue Duration (Days):", font=("Segoe UI", 9), bg="#f8fafc").pack(anchor="w", pady=(8, 2))
issue_days_ent = ttk.Entry(issue_left_frame, width=15)
issue_days_ent.insert(0, "14")
issue_days_ent.pack(anchor="w", pady=2)


def refresh_issue_dropdowns():
    avail_books = [f"{b['id']} - {b['title']}" for b in books if b["status"] == "Available"]
    issue_book_cb["values"] = avail_books
    if avail_books:
        issue_book_cb.current(0)
    else:
        issue_book_cb.set("No Available Books")

    all_m = [f"{m['id']} - {m['name']} ({m['membership_type']})" for m in members]
    issue_member_cb["values"] = all_m
    if all_m:
        issue_member_cb.current(0)


def gui_do_issue():
    b_val = issue_book_cb.get()
    m_val = issue_member_cb.get()

    if not b_val or " - " not in b_val or not m_val or " - " not in m_val:
        messagebox.showwarning("Select Records", "Please select an available book and a registered member.")
        return

    b_id = int(b_val.split(" - ")[0])
    m_id = int(m_val.split(" - ")[0])

    try:
        days = int(issue_days_ent.get().strip() or "14")
    except ValueError:
        days = 14

    rec, err = issue_book(books, members, issued_records, issue_linked_list, op_stack, b_id, m_id, days)
    if err:
        messagebox.showerror("Issue Failed", err)
    else:
        messagebox.showinfo("Success", f"Book issued successfully!\nTransaction ID: {rec['issue_id']}\nDue Date: {rec['due_date']}")
        refresh_books_table()
        refresh_issue_dropdowns()
        refresh_active_issues_table()
        refresh_linked_list_view()
        refresh_stack_table()


ttk.Button(issue_left_frame, text="✅ Confirm Book Issue", command=gui_do_issue).pack(fill="x", pady=12)

# Divider
ttk.Separator(issue_left_frame, orient="horizontal").pack(fill="x", pady=12)

# Quick Return
tk.Label(issue_left_frame, text="📥 Return Book", font=("Segoe UI", 11, "bold"), bg="#f8fafc", fg="#1e293b").pack(anchor="w", pady=(0, 6))
tk.Label(issue_left_frame, text="Select from table on right or enter Book ID:", font=("Segoe UI", 9), bg="#f8fafc").pack(anchor="w")

return_bid_var = tk.StringVar()
return_bid_ent = ttk.Entry(issue_left_frame, textvariable=return_bid_var, width=15)
return_bid_ent.pack(anchor="w", pady=4)


def gui_do_return():
    b_id_str = return_bid_var.get().strip()
    if not b_id_str:
        sel = active_issues_tree.selection()
        if sel:
            b_id_str = str(active_issues_tree.item(sel[0])["values"][1])
        else:
            messagebox.showwarning("Input Required", "Enter a Book ID or select an active issue record from the table.")
            return

    try:
        b_id = int(b_id_str)
    except ValueError:
        messagebox.showerror("Error", "Book ID must be an integer.")
        return

    rec, next_res = return_book(books, issued_records, issue_linked_list, res_queue, op_stack, b_id)
    if not rec:
        messagebox.showerror("Return Error", str(next_res))
    else:
        msg = f"Book ID {b_id} successfully returned and marked Available!"
        if next_res:
            msg += (f"\n\n🔔 [FIFO RESERVATION NOTIFICATION]\n"
                    f"Member '{next_res.get('member_name')}' (ID {next_res.get('member_id')}) "
                    f"is next in the waiting queue for this book!\n"
                    f"Reservation #{next_res.get('reservation_id')} has been dequeued for immediate allocation.")
        messagebox.showinfo("Book Returned", msg)
        return_bid_var.set("")
        refresh_books_table()
        refresh_issue_dropdowns()
        refresh_active_issues_table()
        refresh_queue_table()
        refresh_linked_list_view()
        refresh_stack_table()


ttk.Button(issue_left_frame, text="📥 Process Book Return", command=gui_do_return).pack(fill="x", pady=6)

# Right table: Active Issued Books
issue_right_frame = tk.Frame(tab_issue, bg="#f8fafc")
issue_right_frame.pack(side="left", fill="both", expand=True, padx=10, pady=10)

tk.Label(issue_right_frame, text="📋 Currently Issued Books (Active Transactions)", font=("Segoe UI", 11, "bold"), bg="#f8fafc", fg="#1e293b").pack(anchor="w", pady=(0, 6))

ai_cols = ("Issue ID", "Book ID", "Book Title", "Member ID", "Member Name", "Issue Date", "Due Date", "Status")
active_issues_tree = ttk.Treeview(issue_right_frame, columns=ai_cols, show="headings", height=14)

for col in ai_cols:
    active_issues_tree.heading(col, text=col)
active_issues_tree.column("Issue ID", width=65, anchor="center")
active_issues_tree.column("Book ID", width=60, anchor="center")
active_issues_tree.column("Book Title", width=220)
active_issues_tree.column("Member ID", width=70, anchor="center")
active_issues_tree.column("Member Name", width=140)
active_issues_tree.column("Issue Date", width=85, anchor="center")
active_issues_tree.column("Due Date", width=85, anchor="center")
active_issues_tree.column("Status", width=70, anchor="center")

ai_scroll = ttk.Scrollbar(issue_right_frame, orient="vertical", command=active_issues_tree.yview)
active_issues_tree.configure(yscrollcommand=ai_scroll.set)

active_issues_tree.pack(fill="both", expand=True, side="left")
ai_scroll.pack(fill="y", side="left")


def refresh_active_issues_table():
    active_issues_tree.delete(*active_issues_tree.get_children())
    for rec in issued_records:
        if rec.get("status") == "Active":
            active_issues_tree.insert("", "end", values=(
                rec["issue_id"], rec["book_id"], rec["book_title"],
                rec["member_id"], rec["member_name"], rec["issue_date"],
                rec["due_date"], rec["status"]
            ))
    update_dashboard_cards()


# ==============================================================================
# TAB 5: RESERVATION QUEUE (FIFO)
# ==============================================================================

q_top_frame = tk.Frame(tab_queue, bg="#f8fafc")
q_top_frame.pack(fill="x", padx=10, pady=8)

tk.Label(q_top_frame, text="FIFO Queue Policy: First-Come, First-Served Reservation Waiting Line", font=("Segoe UI", 10, "italic"), bg="#f8fafc", fg="#475569").pack(side="left")

q_cols = ("Queue Position", "Reservation ID", "Book ID", "Book Title", "Member ID", "Member Name", "Request Date")
queue_tree = ttk.Treeview(tab_queue, columns=q_cols, show="headings", height=13)

for col in q_cols:
    queue_tree.heading(col, text=col)
queue_tree.column("Queue Position", width=100, anchor="center")
queue_tree.column("Reservation ID", width=100, anchor="center")
queue_tree.column("Book ID", width=70, anchor="center")
queue_tree.column("Book Title", width=280)
queue_tree.column("Member ID", width=80, anchor="center")
queue_tree.column("Member Name", width=160)
queue_tree.column("Request Date", width=100, anchor="center")

q_scroll = ttk.Scrollbar(tab_queue, orient="vertical", command=queue_tree.yview)
queue_tree.configure(yscrollcommand=q_scroll.set)
queue_tree.pack(fill="both", expand=True, padx=(10, 0), pady=(0, 10), side="left")
q_scroll.pack(fill="y", side="left", padx=(0, 10), pady=(0, 10))


def refresh_queue_table():
    queue_tree.delete(*queue_tree.get_children())
    for idx, r in enumerate(res_queue.get_all(), 1):
        pos_str = f"#{idx} (Front)" if idx == 1 else f"#{idx}"
        queue_tree.insert("", "end", values=(
            pos_str, r.get("reservation_id"), r.get("book_id"),
            r.get("book_title"), r.get("member_id"), r.get("member_name"),
            r.get("request_date")
        ))
    update_dashboard_cards()


def gui_add_reservation():
    # Dialog to add reservation for unavailable book
    r_win = tk.Toplevel(root)
    r_win.title("Create Book Reservation")
    r_win.geometry("400x260")
    r_win.configure(bg="#f8fafc")
    r_win.transient(root)
    r_win.grab_set()

    tk.Label(r_win, text="Select Book to Reserve:", font=("Segoe UI", 9, "bold"), bg="#f8fafc").pack(anchor="w", padx=20, pady=(12, 2))
    b_cb = ttk.Combobox(r_win, state="readonly", width=38)
    b_cb["values"] = [f"{b['id']} - {b['title']} [{b['status']}]" for b in books]
    if b_cb["values"]:
        b_cb.current(0)
    b_cb.pack(padx=20, fill="x")

    tk.Label(r_win, text="Select Member:", font=("Segoe UI", 9, "bold"), bg="#f8fafc").pack(anchor="w", padx=20, pady=(8, 2))
    m_cb = ttk.Combobox(r_win, state="readonly", width=38)
    m_cb["values"] = [f"{m['id']} - {m['name']}" for m in members]
    if m_cb["values"]:
        m_cb.current(0)
    m_cb.pack(padx=20, fill="x")

    def do_reserve():
        b_sel = b_cb.get()
        m_sel = m_cb.get()
        if not b_sel or not m_sel:
            return

        b_id = int(b_sel.split(" - ")[0])
        book = find_book_by_id(books, b_id)
        m_id = int(m_sel.split(" - ")[0])
        member = find_member_by_id(members, m_id)

        res, err = reserve_book(res_queue, op_stack, b_id, book["title"], m_id, member["name"])
        if err:
            messagebox.showerror("Error", err, parent=r_win)
        else:
            messagebox.showinfo("Success", f"Reservation #{res['reservation_id']} queued at position #{res_queue.size()}!", parent=r_win)
            refresh_queue_table()
            refresh_stack_table()
            r_win.destroy()

    btn_f = tk.Frame(r_win, bg="#f8fafc")
    btn_f.pack(pady=18)
    ttk.Button(btn_f, text="Enqueue Reservation", command=do_reserve).pack(side="left", padx=8)
    ttk.Button(btn_f, text="Cancel", command=r_win.destroy).pack(side="left", padx=8)


def gui_dequeue_next():
    if res_queue.is_empty():
        messagebox.showinfo("Queue Empty", "Reservation queue is currently empty.")
        return

    front = res_queue.peek()
    if messagebox.askyesno("Process Next (FIFO)", f"Dequeue Reservation #{front.get('reservation_id')} for {front.get('member_name')}?"):
        served = res_queue.dequeue()
        messagebox.showinfo("Dequeued", f"Served reservation #{served.get('reservation_id')}: {served.get('member_name')} for '{served.get('book_title')}'.")
        refresh_queue_table()


q_btn_frame = tk.Frame(tab_queue, bg="#f8fafc")
q_btn_frame.pack(fill="x", padx=10, pady=(0, 10))
ttk.Button(q_btn_frame, text="➕ Add Book Reservation (Enqueue)", command=gui_add_reservation).pack(side="left", padx=4)
ttk.Button(q_btn_frame, text="⏩ Dequeue Front Member", command=gui_dequeue_next).pack(side="left", padx=4)


# ==============================================================================
# TAB 6: SEARCH & SORT HUB
# ==============================================================================

search_sort_paned = ttk.PanedWindow(tab_search, orient="horizontal")
search_sort_paned.pack(fill="both", expand=True, padx=10, pady=10)

# Left Frame: Searching Algorithms
search_frame = tk.LabelFrame(search_sort_paned, text="🔍 Searching Algorithms (Linear & Binary)", font=("Segoe UI", 10, "bold"), bg="#f8fafc", padx=10, pady=10)
search_sort_paned.add(search_frame, weight=1)

# Linear Search controls
tk.Label(search_frame, text="1. Linear Search (Sequential O(n))", font=("Segoe UI", 10, "bold"), bg="#f8fafc", fg="#1e293b").pack(anchor="w", pady=(0, 4))

ls_f = tk.Frame(search_frame, bg="#f8fafc")
ls_f.pack(fill="x", pady=2)
tk.Label(ls_f, text="Field:", bg="#f8fafc").pack(side="left")
ls_field_cb = ttk.Combobox(ls_f, values=["title", "author", "category", "isbn"], state="readonly", width=10)
ls_field_cb.set("title")
ls_field_cb.pack(side="left", padx=4)

ls_query_ent = ttk.Entry(ls_f, width=18)
ls_query_ent.pack(side="left", padx=4)


def run_linear_search_gui():
    field = ls_field_cb.get()
    q = ls_query_ent.get().strip()
    if not q:
        messagebox.showwarning("Input Required", "Enter a search term.")
        return

    matches, comps = linear_search_books(books, q, field=field)
    search_results_txt.delete("1.0", "end")
    search_results_txt.insert("end", f"=== LINEAR SEARCH RESULTS ===\nField: {field.upper()} | Query: '{q}'\nTotal Comparisons: {comps} (checked {len(books)} books)\nMatches Found: {len(matches)}\n\n")
    for m in matches:
        search_results_txt.insert("end", f"• [ID {m['id']}] {m['title']}\n  Author: {m['author']} | Category: {m['category']} | Status: {m['status']}\n\n")


ttk.Button(ls_f, text="Search", command=run_linear_search_gui).pack(side="left", padx=4)

# Binary Search controls
tk.Label(search_frame, text="2. Binary Search by ID (Sorted O(log n))", font=("Segoe UI", 10, "bold"), bg="#f8fafc", fg="#1e293b").pack(anchor="w", pady=(14, 4))
bs_f = tk.Frame(search_frame, bg="#f8fafc")
bs_f.pack(fill="x", pady=2)
tk.Label(bs_f, text="Target Book ID:", bg="#f8fafc").pack(side="left")
bs_id_ent = ttk.Entry(bs_f, width=12)
bs_id_ent.pack(side="left", padx=4)


def run_binary_search_gui():
    target = bs_id_ent.get().strip()
    if not target:
        messagebox.showwarning("Input Required", "Enter a Book ID.")
        return

    sorted_books, _, _ = bubble_sort_books(books, key="id")
    found, steps, comps = binary_search_books_by_id(sorted_books, target)

    search_results_txt.delete("1.0", "end")
    search_results_txt.insert("end", f"=== BINARY SEARCH TRACE (DIVIDE & CONQUER) ===\nTarget ID: {target}\nCatalogue size: {len(sorted_books)} books\n\n")
    for s in steps:
        search_results_txt.insert("end", f"{s}\n")
    search_results_txt.insert("end", f"\nTotal Comparisons: {comps}\n")
    if found:
        search_results_txt.insert("end", f"MATCH FOUND:\n  Title: {found['title']}\n  Author: {found['author']}\n  Status: {found['status']}\n")
    else:
        search_results_txt.insert("end", "RESULT: Book ID not found in catalogue.\n")


ttk.Button(bs_f, text="Binary Search", command=run_binary_search_gui).pack(side="left", padx=4)

search_results_txt = tk.Text(search_frame, wrap="word", height=15, font=("Consolas", 9), bg="#ffffff")
search_results_txt.pack(fill="both", expand=True, pady=(8, 0))

# Right Frame: Sorting Algorithms
sort_frame = tk.LabelFrame(search_sort_paned, text="⚡ Sorting Algorithms (Bubble & Insertion Sort)", font=("Segoe UI", 10, "bold"), bg="#f8fafc", padx=10, pady=10)
search_sort_paned.add(sort_frame, weight=1)

sort_ctrl = tk.Frame(sort_frame, bg="#f8fafc")
sort_ctrl.pack(fill="x", pady=(0, 8))

tk.Label(sort_ctrl, text="Algorithm:", font=("Segoe UI", 9, "bold"), bg="#f8fafc").pack(side="left")
sort_algo_cb = ttk.Combobox(sort_ctrl, values=["Bubble Sort", "Insertion Sort"], state="readonly", width=14)
sort_algo_cb.set("Bubble Sort")
sort_algo_cb.pack(side="left", padx=4)

tk.Label(sort_ctrl, text="Key:", font=("Segoe UI", 9, "bold"), bg="#f8fafc").pack(side="left", padx=(8, 0))
sort_key_cb = ttk.Combobox(sort_ctrl, values=["title", "year", "author", "category", "id"], state="readonly", width=10)
sort_key_cb.set("title")
sort_key_cb.pack(side="left", padx=4)


def run_sort_gui():
    algo = sort_algo_cb.get()
    key = sort_key_cb.get()

    sort_results_txt.delete("1.0", "end")

    if algo == "Bubble Sort":
        sorted_res, swaps, comps = bubble_sort_books(books, key=key)
        sort_results_txt.insert("end", f"=== BUBBLE SORT RESULTS ===\nSort Key: {key.upper()}\nTotal Elements: {len(sorted_res)}\nTotal Adjacent Swaps: {swaps}\nTotal Key Comparisons: {comps}\n\n")
    else:
        sorted_res, shifts, comps = insertion_sort_books(books, key=key)
        sort_results_txt.insert("end", f"=== INSERTION SORT RESULTS ===\nSort Key: {key.upper()}\nTotal Elements: {len(sorted_res)}\nTotal Shifts/Insertions: {shifts}\nTotal Key Comparisons: {comps}\n\n")

    sort_results_txt.insert("end", f"{'#':<4} {'Key Value':<32} {'Book Title'}\n")
    sort_results_txt.insert("end", "-" * 75 + "\n")
    for idx, b in enumerate(sorted_res, 1):
        kv = str(b.get(key, ""))[:30]
        sort_results_txt.insert("end", f"{idx:<4} {kv:<32} {b['title']}\n")


ttk.Button(sort_ctrl, text="Execute Sort", command=run_sort_gui).pack(side="left", padx=8)

sort_results_txt = tk.Text(sort_frame, wrap="word", height=15, font=("Consolas", 9), bg="#ffffff")
sort_results_txt.pack(fill="both", expand=True)


# ==============================================================================
# TAB 7: SINGLY LINKED LIST VIEWER
# ==============================================================================

ll_ctrl_frame = tk.Frame(tab_linkedlist, bg="#f8fafc")
ll_ctrl_frame.pack(fill="x", padx=10, pady=8)

tk.Label(ll_ctrl_frame, text="Display Linked List:", font=("Segoe UI", 9, "bold"), bg="#f8fafc").pack(side="left")
ll_mode_var = tk.StringVar(value="Active Issued Books")
ll_mode_cb = ttk.Combobox(ll_ctrl_frame, textvariable=ll_mode_var, values=["Active Issued Books", "Digital Documents"], state="readonly", width=22)
ll_mode_cb.pack(side="left", padx=6)

ll_canvas_frame = tk.Frame(tab_linkedlist, bg="white", bd=1, relief="solid")
ll_canvas_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))

ll_text = tk.Text(ll_canvas_frame, wrap="word", font=("Consolas", 10), bg="white")
ll_text.pack(fill="both", expand=True, padx=10, pady=10)


def refresh_linked_list_view():
    ll_text.delete("1.0", "end")
    mode = ll_mode_var.get()

    if mode == "Active Issued Books":
        target_ll = issue_linked_list
        id_key = "issue_id"
        title_key = "book_title"
        header_name = "ACTIVE ISSUED BOOKS LINKED LIST"
    else:
        target_ll = doc_linked_list
        id_key = "id"
        title_key = "title"
        header_name = "DIGITAL DOCUMENTS LINKED LIST"

    ll_text.insert("end", f"================================================================================\n")
    ll_text.insert("end", f"           {header_name} (POINTER CHAIN)\n")
    ll_text.insert("end", f"================================================================================\n")
    ll_text.insert("end", f"Head Pointer Address: {'0x' + hex(id(target_ll.head))[2:].upper() if target_ll.head else 'NULL'}\n")
    ll_text.insert("end", f"Total Nodes in Chain: {target_ll.size()}\n\n")

    current = target_ll.head
    idx = 1
    while current is not None:
        rec = current.data
        if isinstance(rec, dict):
            i_val = rec.get(id_key)
            t_val = rec.get(title_key, "Untitled")
            extra = f" | Member: {rec.get('member_name')}" if "member_name" in rec else f" | Format: {rec.get('format')}"
        else:
            i_val = idx
            t_val = str(rec)
            extra = ""

        next_ptr_str = f"0x{hex(id(current.next))[2:].upper()}" if current.next else "NULL"
        node_box = (
            f"+-------------------------------------------------------------------------+\n"
            f"| Node #{idx:02d} [ID: {i_val}] --> '{t_val[:40]}'{extra}\n"
            f"| Node Memory: 0x{hex(id(current))[2:].upper()} | Next Pointer: {next_ptr_str}\n"
            f"+-------------------------------------------------------------------------+\n"
            f"                                    |\n"
            f"                                    v\n"
        )
        ll_text.insert("end", node_box)
        current = current.next
        idx += 1

    ll_text.insert("end", "                             [ NULL (End of Chain) ]\n")


ll_mode_cb.bind("<<ComboboxSelected>>", lambda e: refresh_linked_list_view())


# ==============================================================================
# TAB 8: OPERATIONS STACK & UNDO (LIFO)
# ==============================================================================

stk_top_frame = tk.Frame(tab_stack, bg="#f8fafc")
stk_top_frame.pack(fill="x", padx=10, pady=8)

tk.Label(stk_top_frame, text="LIFO Operation Stack: Push on action, Pop on Undo", font=("Segoe UI", 10, "italic"), bg="#f8fafc", fg="#475569").pack(side="left")


def gui_do_undo():
    if op_stack.is_empty():
        messagebox.showinfo("Undo", "Stack is empty. No operations to undo.")
        return

    top_op = op_stack.peek()
    action = top_op.get("action")
    details = top_op.get("details", "")

    if messagebox.askyesno("Confirm Undo", f"Are you sure you want to revert the most recent operation?\n\nAction: {action}\nDetails: {details}"):
        ok, msg = undo_last_operation(op_stack, books, documents, issued_records,
                                      book_bst, issue_linked_list, doc_linked_list, res_queue)
        if ok:
            messagebox.showinfo("Undo Result", msg)
            refresh_books_table()
            refresh_docs_table()
            refresh_active_issues_table()
            refresh_queue_table()
            refresh_linked_list_view()
            refresh_stack_table()
            refresh_bst_info()
        else:
            messagebox.showerror("Undo Error", msg)


ttk.Button(stk_top_frame, text="⏪ Undo Last Operation (Pop Stack)", command=gui_do_undo).pack(side="right", padx=6)

stk_cols = ("Stack Level", "Timestamp", "Action Type", "Operation Description")
stack_tree = ttk.Treeview(tab_stack, columns=stk_cols, show="headings", height=14)

for col in stk_cols:
    stack_tree.heading(col, text=col)
stack_tree.column("Stack Level", width=100, anchor="center")
stack_tree.column("Timestamp", width=160, anchor="center")
stack_tree.column("Action Type", width=130, anchor="center")
stack_tree.column("Operation Description", width=450)

stk_scroll = ttk.Scrollbar(tab_stack, orient="vertical", command=stack_tree.yview)
stack_tree.configure(yscrollcommand=stk_scroll.set)
stack_tree.pack(fill="both", expand=True, padx=(10, 0), pady=(0, 10), side="left")
stk_scroll.pack(fill="y", side="left", padx=(0, 10), pady=(0, 10))


def refresh_stack_table():
    stack_tree.delete(*stack_tree.get_children())
    all_ops = op_stack.get_all()
    for idx, item in enumerate(all_ops, 1):
        pos = f"Top #{idx}" if idx == 1 else f"Level #{idx}"
        stack_tree.insert("", "end", values=(
            pos, item.get("timestamp", ""), item.get("action", ""), item.get("details", "")
        ))


# ==============================================================================
# TAB 9: BINARY SEARCH TREE (BST)
# ==============================================================================

bst_top_frame = tk.Frame(tab_bst, bg="#f8fafc")
bst_top_frame.pack(fill="x", padx=10, pady=8)

bst_info_lbl = tk.Label(bst_top_frame, text="BST Nodes: 0", font=("Segoe UI", 10, "bold"), bg="#f8fafc", fg="#1e293b")
bst_info_lbl.pack(side="left", padx=4)


def bst_traversal(mode):
    bst_output_txt.delete("1.0", "end")
    if mode == "inorder":
        keys = [b["id"] if isinstance(b, dict) else b for b in book_bst.inorder()]
        bst_output_txt.insert("end", f"=== BST INORDER TRAVERSAL (LEFT, ROOT, RIGHT) ===\nYields keys in strictly sorted ascending order:\n\n{keys}\n")
    elif mode == "preorder":
        keys = book_bst.preorder()
        bst_output_txt.insert("end", f"=== BST PREORDER TRAVERSAL (ROOT, LEFT, RIGHT) ===\nUseful for tree cloning and serialization:\n\n{keys}\n")
    elif mode == "postorder":
        keys = book_bst.postorder()
        bst_output_txt.insert("end", f"=== BST POSTORDER TRAVERSAL (LEFT, RIGHT, ROOT) ===\nUseful for bottom-up node evaluations:\n\n{keys}\n")
    elif mode == "tree":
        bst_output_txt.insert("end", "=== BST HIERARCHICAL ASCII DIAGRAM ===\n\n")
        bst_output_txt.insert("end", book_bst.get_ascii_tree())


ttk.Button(bst_top_frame, text="Inorder (Sorted)", command=lambda: bst_traversal("inorder")).pack(side="left", padx=4)
ttk.Button(bst_top_frame, text="Preorder", command=lambda: bst_traversal("preorder")).pack(side="left", padx=4)
ttk.Button(bst_top_frame, text="Postorder", command=lambda: bst_traversal("postorder")).pack(side="left", padx=4)
ttk.Button(bst_top_frame, text="Show Tree Diagram", command=lambda: bst_traversal("tree")).pack(side="left", padx=4)

bst_output_txt = tk.Text(tab_bst, wrap="word", font=("Consolas", 10), bg="white")
bst_output_txt.pack(fill="both", expand=True, padx=10, pady=(0, 10))


def refresh_bst_info():
    bst_info_lbl.config(text=f"BST Nodes: {book_bst.size()} books indexed by ID")


# ==============================================================================
# TAB 10: LIBRARY GRAPH & AISLE MAP (BFS / DFS)
# ==============================================================================

graph_top = tk.Frame(tab_graph, bg="#f8fafc")
graph_top.pack(fill="x", padx=10, pady=8)

tk.Label(graph_top, text="Start Traversal Section:", font=("Segoe UI", 9, "bold"), bg="#f8fafc").pack(side="left")
g_start_cb = ttk.Combobox(graph_top, values=library_categories, state="readonly", width=18)
g_start_cb.set("Computer Science")
g_start_cb.pack(side="left", padx=6)

graph_canvas = tk.Canvas(tab_graph, bg="white", height=340)
graph_canvas.pack(fill="both", expand=True, padx=10, pady=(0, 6))

graph_log_txt = tk.Text(tab_graph, height=5, font=("Consolas", 9), bg="#f1f5f9")
graph_log_txt.pack(fill="x", padx=10, pady=(0, 10))

# Coordinates for 6 sections on canvas
node_coords = {
    "Computer Science": (220, 90),
    "Data Science": (480, 90),
    "Mathematics": (350, 220),
    "Engineering": (160, 260),
    "Business": (620, 200),
    "Literature": (520, 310)
}


def draw_library_graph(highlight_nodes=None):
    graph_canvas.delete("all")
    highlight_nodes = highlight_nodes or []

    # Draw edges
    edges = lib_graph.get_all_edges()
    for u, v in edges:
        if u in node_coords and v in node_coords:
            x1, y1 = node_coords[u]
            x2, y2 = node_coords[v]
            graph_canvas.create_line(x1, y1, x2, y2, fill="#94a3b8", width=2)

    # Draw nodes
    for name, (x, y) in node_coords.items():
        is_hl = name in highlight_nodes
        fill_color = "#3b82f6" if is_hl else "#0f172a"
        outline_color = "#f59e0b" if is_hl else "#334155"

        r = 28
        graph_canvas.create_oval(x - r, y - r, x + r, y + r, fill=fill_color, outline=outline_color, width=3)
        graph_canvas.create_text(x, y - 38, text=name, font=("Segoe UI", 9, "bold"), fill="#1e293b")


def run_bfs_traversal():
    start = g_start_cb.get()
    order = lib_graph.bfs(start)
    draw_library_graph(highlight_nodes=order)
    graph_log_txt.delete("1.0", "end")
    graph_log_txt.insert("end", f"=== BFS (BREADTH-FIRST SEARCH) TRAVERSAL ===\n")
    graph_log_txt.insert("end", f"Explores nearby adjacent sections layer by layer using FIFO Queue:\n")
    graph_log_txt.insert("end", " -> ".join(order) + "\n")


def run_dfs_traversal():
    start = g_start_cb.get()
    order = lib_graph.dfs(start)
    draw_library_graph(highlight_nodes=order)
    graph_log_txt.delete("1.0", "end")
    graph_log_txt.insert("end", f"=== DFS (DEPTH-FIRST SEARCH) TRAVERSAL ===\n")
    graph_log_txt.insert("end", f"Explores deeply along aisles before backtracking using Recursion/Stack:\n")
    graph_log_txt.insert("end", " -> ".join(order) + "\n")


ttk.Button(graph_top, text="Run BFS Traversal", command=run_bfs_traversal).pack(side="left", padx=4)
ttk.Button(graph_top, text="Run DFS Traversal", command=run_dfs_traversal).pack(side="left", padx=4)
ttk.Button(graph_top, text="Reset Graph", command=lambda: draw_library_graph()).pack(side="left", padx=4)


# ==============================================================================
# TAB 11: REPORTS & ANALYTICS
# ==============================================================================

reports_txt = tk.Text(tab_reports, wrap="word", font=("Consolas", 10), bg="white")
reports_txt.pack(fill="both", expand=True, padx=10, pady=10)


def generate_reports():
    stats = get_dashboard_metrics(books, documents, members, issued_records, res_queue)
    reports_txt.delete("1.0", "end")

    cat_counts = {}
    for b in books:
        c = b["category"]
        cat_counts[c] = cat_counts.get(c, 0) + 1

    reports_txt.insert("end", "================================================================================\n")
    reports_txt.insert("end", "             DIGITAL LIBRARY & DOCUMENT MANAGEMENT SYSTEM\n")
    reports_txt.insert("end", "                      EXECUTIVE SUMMARY REPORT\n")
    reports_txt.insert("end", "================================================================================\n\n")
    reports_txt.insert("end", f"Student Name: PATEL RUDRAKUMAR BRIJESHBHAI\n")
    reports_txt.insert("end", f"Roll Number:  ADT26COMM0728\n")
    reports_txt.insert("end", f"Project Type: Data Structures and Algorithms Mini Project\n\n")

    reports_txt.insert("end", "1. KEY PERFORMANCE METRICS\n")
    reports_txt.insert("end", "--------------------------------------------------------------------------------\n")
    reports_txt.insert("end", f"• Total Catalogue Books:        {stats['total_books']}\n")
    reports_txt.insert("end", f"• Available for Circulation:    {stats['available_books']} ({stats['available_books']/stats['total_books']*100:.1f}%)\n")
    reports_txt.insert("end", f"• Currently Issued Books:       {stats['issued_books']} ({stats['issued_books']/stats['total_books']*100:.1f}%)\n")
    reports_txt.insert("end", f"• Digital Document Records:     {stats['total_documents']}\n")
    reports_txt.insert("end", f"• Registered Library Members:   {stats['total_members']}\n")
    reports_txt.insert("end", f"• Pending Waiting Reservations: {stats['pending_reservations']}\n\n")

    reports_txt.insert("end", "2. BOOKS PER CATEGORY DISTRIBUTION\n")
    reports_txt.insert("end", "--------------------------------------------------------------------------------\n")
    for cat, cnt in sorted(cat_counts.items()):
        bar = "█" * (cnt * 2)
        reports_txt.insert("end", f"{cat:<24} : {cnt:2d} books {bar}\n")

    reports_txt.insert("end", "\n3. CURRENT ACTIVE ISSUES\n")
    reports_txt.insert("end", "--------------------------------------------------------------------------------\n")
    for r in issued_records:
        if r.get("status") == "Active":
            reports_txt.insert("end", f"• [Issue #{r['issue_id']}] '{r['book_title']}' -> {r['member_name']} (Due: {r['due_date']})\n")

    reports_txt.insert("end", "\n4. DATA STRUCTURES IMPLEMENTED & VERIFIED\n")
    reports_txt.insert("end", "--------------------------------------------------------------------------------\n")
    reports_txt.insert("end", "• Python List:           Catalogue and member repository storage\n")
    reports_txt.insert("end", "• Singly Linked List:    Dynamic chains of active issues and documents\n")
    reports_txt.insert("end", "• Stack (LIFO):          Operation log tracking and Undo functionality\n")
    reports_txt.insert("end", "• Queue (FIFO):          Reservation waiting list management\n")
    reports_txt.insert("end", "• Binary Search Tree:    Hierarchical O(log n) Book ID indexing & Inorder traversal\n")
    reports_txt.insert("end", "• Graph:                 Section relationships traversed with BFS and DFS\n")
    reports_txt.insert("end", "• Searching:             Linear Search and Binary Search\n")
    reports_txt.insert("end", "• Sorting:               Bubble Sort and Insertion Sort\n")
    reports_txt.insert("end", "================================================================================\n")


ttk.Button(tab_reports, text="🔄 Refresh Report", command=generate_reports).pack(padx=10, pady=(0, 10), anchor="w")


# ==============================================================================
# INITIAL LOAD & REFRESH ALL
# ==============================================================================

def refresh_all_tabs():
    refresh_books_table()
    refresh_docs_table()
    refresh_members_table()
    refresh_issue_dropdowns()
    refresh_active_issues_table()
    refresh_queue_table()
    refresh_linked_list_view()
    refresh_stack_table()
    refresh_bst_info()
    bst_traversal("inorder")
    draw_library_graph()
    generate_reports()
    update_dashboard_cards()


refresh_all_tabs()

if __name__ == "__main__":
    root.mainloop()
