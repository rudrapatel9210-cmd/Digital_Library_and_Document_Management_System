"""
Queue Data Structure Implementation for Digital Library System.
Uses FIFO (First-In-First-Out) order to manage book reservations and waiting lists.

Student: PATEL RUDRAKUMAR BRIJESHBHAI (ADT26COMM0728)
"""


class ReservationQueue:
    """
    A custom FIFO (First-In-First-Out) Queue implementation.
    Used to manage book reservations when books are currently issued.
    """

    def __init__(self):
        """Initialize an empty reservation queue."""
        self.queue = []

    def enqueue(self, reservation):
        """
        Add a reservation request to the rear of the queue.
        
        :param reservation: dict containing reservation details
                           (reservation_id, book_id, book_title, member_id, member_name, request_date)
        """
        self.queue.append(reservation)

    def dequeue(self):
        """
        Remove and return the reservation request at the front of the queue.
        Returns None if queue is empty.
        """
        if self.is_empty():
            print("Queue Underflow: Reservation queue is empty.")
            return None
        return self.queue.pop(0)

    def peek(self):
        """
        View the front reservation without removing it.
        Returns None if queue is empty.
        """
        if self.is_empty():
            print("Reservation queue is empty. Nothing to peek.")
            return None
        return self.queue[0]

    def is_empty(self):
        """Check if queue is empty."""
        return len(self.queue) == 0

    def size(self):
        """Return number of pending reservations in the queue."""
        return len(self.queue)

    def get_all(self):
        """Return a copy of all reservations in FIFO order."""
        return list(self.queue)

    def get_reservations_for_book(self, book_id):
        """
        Get all reservations queued for a specific book ID in arrival order.
        """
        return [r for r in self.queue if r.get("book_id") == book_id]

    def dequeue_for_book(self, book_id):
        """
        Remove and return the FIRST reservation waiting for a specific book ID (FIFO).
        Used when an issued book is returned to notify the next waiting member.
        """
        for i, res in enumerate(self.queue):
            if res.get("book_id") == book_id:
                return self.queue.pop(i)
        return None

    def remove_by_id(self, reservation_id):
        """
        Cancel/remove a reservation by reservation_id.
        Returns the removed reservation or None.
        """
        for i, res in enumerate(self.queue):
            if res.get("reservation_id") == reservation_id:
                return self.queue.pop(i)
        return None

    def display(self):
        """Display all reservation requests in FIFO order."""
        if self.is_empty():
            print("Reservation queue is empty. No members waiting.")
            return

        print("\n--- RESERVATION QUEUE (FRONT TO REAR / FIFO) ---")
        for index, item in enumerate(self.queue, 1):
            if isinstance(item, dict):
                r_id = item.get("reservation_id")
                b_title = item.get("book_title", "Unknown Book")
                m_name = item.get("member_name", "Unknown Member")
                date = item.get("request_date", "")
                print(f"{index}. [Res #{r_id}] Member: {m_name} | Book: {b_title} | Date: {date}")
            else:
                print(f"{index}. {item}")
        print("-------------------------------------------------")
