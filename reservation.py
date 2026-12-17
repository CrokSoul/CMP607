
from collections import deque


class ReservationQueue:
# Create an empty queue for book reservations
    def __init__(self):
        self.queue = deque()

# Add a member to the reservation queue
    def add_reservation(self, member_id):
        if member_id in self.queue:
            return False

        self.queue.append(member_id)
        return True

# Remove and return the first member in the queue
    def next_member(self):
        if not self.queue:
            return None

        return self.queue.popleft()

# Check if the reservation queue is empty
    def is_empty(self):
        return len(self.queue) == 0

# Return all members waiting for the book
    def get_reservations(self):
        return list(self.queue)

# Check whether a member is already waiting
    def has_member(self, member_id):
        return member_id in self.queue

# Remove a member from the reservation queue
    def remove_reservation(self, member_id):
        if member_id not in self.queue:
            return False

        self.queue.remove(member_id)
        return True
