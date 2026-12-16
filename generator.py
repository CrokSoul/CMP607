
import random

from book import Book
from member import Member


BOOK_TITLES = [
    "Python Basics",
    "Data Structures",
    "Software Engineering",
    "Computer Networks",
    "Database Systems",
    "Cyber Security",
    "Artificial Intelligence",
    "Machine Learning",
    "Web Development",
    "Cloud Computing",
    "Operating Systems",
    "Algorithms and Programming",
    "Computer Science",
    "Data Analytics",
    "Mobile Development"
]

AUTHORS = [
    "John Smith",
    "Jane Brown",
    "Robert Wilson",
    "Emily Taylor",
    "David Johnson",
    "Michael Anderson",
    "Sarah Williams",
    "James Martin",
    "Olivia Davies",
    "Daniel Thomas"
]

GENRES = [
    "Programming",
    "Computing",
    "Technology",
    "Science",
    "Education"
]

FIRST_NAMES = [
    "James", "Emma", "Oliver", "Sophia",
    "Noah", "Olivia", "Liam", "Amelia",
    "William", "Charlotte", "Lucas", "Mia"
]

LAST_NAMES = [
    "Smith", "Brown", "Wilson",
    "Taylor", "Johnson", "Davies",
    "Martin", "Thomas", "Anderson"
]


# Generate a chosen number of random books with unique IDs
def generate_books(library, count):
    generated = 0

    while generated < count:
        isbn = f"B{library.next_book_id:04d}"
        library.next_book_id += 1

        if isbn in library.books:
            continue

        title = random.choice(BOOK_TITLES)
        author = random.choice(AUTHORS)
        genre = random.choice(GENRES)

        book = Book(title, author, isbn, genre)
        library.books[isbn] = book

        generated += 1

    print(f"\nSuccessfully generated {generated} books!")
    print(f"Total books: {len(library.books)}")


# Generate a chosen number of random members with unique IDs
def generate_members(library, count):
    generated = 0

    while generated < count:
        member_id = f"M{library.next_member_id:04d}"
        library.next_member_id += 1

        if member_id in library.members:
            continue

        first_name = random.choice(FIRST_NAMES)
        last_name = random.choice(LAST_NAMES)

        name = f"{first_name} {last_name}"

        member = Member(member_id, name)
        library.members[member_id] = member

        generated += 1

    print(f"\nSuccessfully generated {generated} members!")
    print(f"Total members: {len(library.members)}")
