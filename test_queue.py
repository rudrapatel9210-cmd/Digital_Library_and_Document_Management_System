"""
Test Script: Reservation Queue Implementation (FIFO)
Tests enqueue, dequeue, peek, is_empty, size, display,
FIFO arrival order processing, and book-specific reservation handling.

Student: PATEL RUDRAKUMAR BRIJESHBHAI (ADT26COMM0728)
"""

from structure.queue import ReservationQueue

print("=" * 60)
print("TESTING RESERVATION QUEUE (FIFO)")
print("=" * 60)

queue = ReservationQueue()
print(f"Initial queue empty: {queue.is_empty()}, size: {queue.size()}")

# 1. Edge Case: Dequeue and peek on empty queue
print("\nAttempting dequeue on empty queue:")
res = queue.dequeue()
assert res is None, "Dequeuing an empty queue must return None."

print("Attempting peek on empty queue:")
peek_res = queue.peek()
assert peek_res is None, "Peeking an empty queue must return None."

# 2. Enqueue reservations
sample_requests = [
    {
        "reservation_id": 301,
        "book_id": 102,
        "book_title": "Clean Code",
        "member_id": 1001,
        "member_name": "Aarav Sharma",
        "request_date": "2026-02-15"
    },
    {
        "reservation_id": 302,
        "book_id": 102,
        "book_title": "Clean Code",
        "member_id": 1002,
        "member_name": "Ananya Patel",
        "request_date": "2026-02-16"
    },
    {
        "reservation_id": 303,
        "book_id": 104,
        "book_title": "Artificial Intelligence",
        "member_id": 1003,
        "member_name": "Dr. Rajesh Kothari",
        "request_date": "2026-02-17"
    }
]

print("\nEnqueueing 3 reservation requests in arrival order...")
for r in sample_requests:
    queue.enqueue(r)

print(f"Queue size after enqueue: {queue.size()}")
assert queue.size() == 3

# 3. Peek front element
front = queue.peek()
print(f"\nPeek Front Reservation: #{front['reservation_id']} for {front['member_name']}")
assert front["reservation_id"] == 301

# 4. Display queue
queue.display()

# 5. FIFO Dequeue test
served1 = queue.dequeue()
print(f"\nServed First (FIFO): #{served1['reservation_id']} ({served1['member_name']})")
assert served1["reservation_id"] == 301
assert queue.size() == 2

# 6. Dequeue for specific book ID (e.g. when book 104 is returned)
print("\nServing next member waiting for Book ID 104:")
served_ai = queue.dequeue_for_book(104)
print(f"Served for Book 104: #{served_ai['reservation_id']} ({served_ai['member_name']})")
assert served_ai["book_id"] == 104
assert queue.size() == 1

# 7. Cancel remaining reservation
print("\nCancelling remaining reservation #302:")
cancelled = queue.remove_by_id(302)
assert cancelled is not None and cancelled["reservation_id"] == 302
assert queue.is_empty()

print("All Reservation Queue tests passed successfully!\n")
