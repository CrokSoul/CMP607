from reservation import ReservationQueue

class Book:
# Set the information for a new book
    def __init__(self, title, author, isbn, genre):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.genre = genre
        self.available = True
        self.borrow_count = 0
        self.reservations = ReservationQueue()
