
import os
import subprocess

from book import Book
from member import Member
from generator import generate_books, generate_members

from menu_helpers import (
    select_member,
    select_book,
    select_borrowed_book,
    show_all_books,
    show_all_members,
    display_paginated,
    select_record
)

from search_book import linear_search, sort_by_popularity


class Library:
# Create empty dictionaries for books and members
    def __init__(self):
        self.books = {}
        self.members = {}

        self.next_book_id = 1
        self.next_member_id = 1

# Book Management
# Add a new book if its ISBN does not exist
    def add_book(self, book):
        if book.isbn in self.books:
            print("Book already exists!")
        else:
            self.books[book.isbn] = book
            print("Book added successfully!")

# Display all books stored in the library
    def view_books(self):
        if not self.books:
            print("Library is empty!")
            return

        print(f"Total books: {len(self.books)}\n")

        for book in self.books.values():
            print(
                f"{book.isbn} - {book.title} - "
                f"{book.author} - {book.genre}"
            )

# Search for a book using its ISBN
    def search_book(self, isbn):
        if isbn in self.books:
            book = self.books[isbn]
            print("Found:", book.title, "-", book.author)
        else:
            print("Book not found!")

# Remove a book if it is not currently borrowed or reserved
    def remove_book(self, isbn):
        if isbn not in self.books:
            print("Book not found!")
            return

        book = self.books[isbn]

        if not book.available:
            print("Borrowed books cannot be removed!")
            return

        if not book.reservations.is_empty():
            print("Reserved books cannot be removed!")
            return

        del self.books[isbn]
        print("Book removed successfully!")


# Update book information without changing its ISBN
    def update_book(self, isbn):
        if isbn not in self.books:
            print("Book not found!")
            return

        book = self.books[isbn]

        print("Leave blank to keep current information.")

        title = input("New title: ")
        author = input("New author: ")
        genre = input("New genre: ")

        if title.strip():
            book.title = title.strip()

        if author.strip():
            book.author = author.strip()

        if genre.strip():
            book.genre = genre.strip()

        print("Book updated successfully!")

# Member Management
# Register a new member with a unique ID
    def add_member(self, member):
        if member.member_id in self.members:
            print("Member already exists!")
        else:
            self.members[member.member_id] = member
            print("Member added successfully!")

# Display all registered library members
    def view_members(self):
        if not self.members:
            print("No members registered!")
            return

        print(f"Total members: {len(self.members)}\n")

        for member in self.members.values():
            print(member.member_id, "-", member.name)

# Search for a member using their ID
    def search_member(self, member_id):
        if member_id in self.members:
            member = self.members[member_id]
            print("Found:", member.member_id, "-", member.name)
        else:
            print("Member not found!")

# Remove a member if they have no borrowed books or reservations
    def remove_member(self, member_id):
        if member_id not in self.members:
            print("Member not found!")
            return

        member = self.members[member_id]

        if member.borrowed_books:
            print("Cannot remove member with borrowed books!")
            return

        for book in self.books.values():
            if book.reservations.has_member(member_id):
                print("Cannot remove member with active reservations!")
                return

        del self.members[member_id]
        print("Member removed successfully!")


# Borrowing Management
# Allow a member to borrow an available book
    def borrow_book(self, member_id, isbn):
        if member_id not in self.members:
            print("Member not found!")
            return

        if isbn not in self.books:
            print("Book not found!")
            return

        book = self.books[isbn]
        member = self.members[member_id]

        if not book.available:
            print("Book is already borrowed!")
            return

        book.available = False
        member.borrowed_books.append(isbn)
        book.borrow_count += 1

        print(f"Book '{book.title}' borrowed successfully by {member.name}!")
    
# Return a book, make it available and give it to the next member in the queue
    def return_book(self, member_id, isbn):
        if member_id not in self.members:
            print("Member not found!")
            return

        if isbn not in self.books:
            print("Book not found!")
            return

        member = self.members[member_id]
        book = self.books[isbn]

        if isbn not in member.borrowed_books:
            print("This member has not borrowed this book!")
            return

        member.borrowed_books.remove(isbn)

        print(f"Book '{book.title}' returned by {member.name}!")

        if not book.reservations.is_empty():
            next_member_id = book.reservations.next_member()
            next_member = self.members[next_member_id]

            next_member.borrowed_books.append(isbn)
            book.available = False
            book.borrow_count += 1

            print("\nBook automatically assigned to the next member!")
            print(f"Member: {next_member.name}")
            print(f"Member ID: {next_member.member_id}")

        else:
            book.available = True
            print("Book is now available!")


# Display all books borrowed by a selected member
    def view_borrowed_books(self, member_id):
        if member_id not in self.members:
            print("Member not found!")
            return

        member = self.members[member_id]

        if not member.borrowed_books:
            print("This member has no borrowed books!")
            return

        print(f"Books borrowed by {member.name}:")

        for isbn in member.borrowed_books:
            book = self.books[isbn]
            print(f"{book.isbn} - {book.title} - {book.author}")

# Add a member to the waiting queue for a borrowed book
    def reserve_book(self, member_id, isbn):
        if member_id not in self.members:
            print("Member not found!")
            return

        if isbn not in self.books:
            print("Book not found!")
            return

        book = self.books[isbn]
        member = self.members[member_id]

        if book.available:
            print("This book is available and does not need a reservation!")
            return

        if isbn in member.borrowed_books:
            print("You cannot reserve a book you already borrowed!")
            return

        if not book.reservations.add_reservation(member_id):
            print("This member is already in the reservation queue!")
            return

        print(f"Book '{book.title}' reserved successfully!")
        print(f"Member: {member.name}")
        print(f"Queue position: {len(book.reservations.queue)}")

# Display members waiting for a selected book
    def view_reservations(self, isbn):
        if isbn not in self.books:
            print("Book not found!")
            return

        book = self.books[isbn]
        reservations = book.reservations.get_reservations()

        if not reservations:
            print("No reservations for this book!")
            return

        print(f"Reservation queue for '{book.title}':")

        for position, member_id in enumerate(reservations, start=1):
            member = self.members[member_id]
            print(f"{position}. {member.member_id} - {member.name}")


# Console Interface
# Clear the terminal screen before displaying the menu
def clear_screen():
    if os.name == "nt":
        subprocess.run("cls", shell=True, check=False)
    else:
        subprocess.run(["clear"], check=False)


# Get the number of records the user wants to generate
def get_generation_count():
    try:
        count = int(input("How many records? "))

        if count <= 0:
            print("Please enter a positive number!")
            return None

        if count > 100000:
            print("Maximum is 100000 records at once!")
            return None

        return count

    except ValueError:
        print("Invalid number!")
        return None


# Display the main menu and handle user choices
def main():
    library = Library()

    while True:
        clear_screen()

        print("=" * 50)
        print("          NCL-COLL LIBRARY SYSTEM")
        print("=" * 50)

        print("\n  BOOK MANAGEMENT")
        print("  1. Add Book")
        print("  2. View All Books")
        print("  3. Search Book")
        print("  4. Remove Book")
        print("  5. Update Book")

        print("\n  MEMBER MANAGEMENT")
        print("  6. Register Member")
        print("  7. View Members")
        print("  8. Search Member")
        print("  9. Remove Member")

        print("\n  DATA GENERATION")
        print("  10. Generate Random Books")
        print("  11. Generate Random Members")

        print("\n  BORROWING MANAGEMENT")
        print("  12. Borrow Book")
        print("  13. Return Book")
        print("  14. View Borrowed Books")

        print("\n  SEARCHING AND SORTING")
        print("  15. Advanced Book Search")
        print("  16. Sort Books by Popularity")

        print("\n  RESERVATION MANAGEMENT")
        print("  17. Reserve Book")
        print("  18. View Reservations")

        print("\n  0. Exit")
        print("-" * 50)

        choice = input("Enter your choice: ").strip()

        clear_screen()
        print("-" * 50)

        if choice == "1":
            print("ADD BOOK\n")

            title = input("Enter title: ").strip()
            author = input("Enter author: ").strip()
            isbn = input("Enter ISBN: ").strip()
            genre = input("Enter genre: ").strip()

            if not all([title, author, isbn, genre]):
                print("All book fields are required!")
            else:
                book = Book(title, author, isbn, genre)
                library.add_book(book)

        elif choice == "2":
            show_all_books(library)
            continue

        elif choice == "3":
            print("SEARCH BOOK\n")
            isbn = input("Enter ISBN: ").strip()
            library.search_book(isbn)

        elif choice == "4":
            print("REMOVE BOOK\n")
            isbn = input("Enter ISBN: ").strip()
            library.remove_book(isbn)

        elif choice == "5":
            print("UPDATE BOOK\n")
            isbn = input("Enter ISBN: ").strip()
            library.update_book(isbn)

        elif choice == "6":
            print("REGISTER MEMBER\n")

            member_id = input("Enter Member ID: ").strip()
            name = input("Enter Member Name: ").strip()

            if not member_id or not name:
                print("Member ID and name cannot be empty!")
            else:
                member = Member(member_id, name)
                library.add_member(member)

        elif choice == "7":
            show_all_members(library)
            continue

        elif choice == "8":
            print("SEARCH MEMBER\n")
            member_id = input("Enter Member ID: ").strip()
            library.search_member(member_id)

        elif choice == "9":
            print("REMOVE MEMBER\n")
            member_id = input("Enter Member ID: ").strip()
            library.remove_member(member_id)

        elif choice == "10":
            print("GENERATE RANDOM BOOKS\n")

            count = get_generation_count()

            if count is not None:
                generate_books(library, count)

        elif choice == "11":
            print("GENERATE RANDOM MEMBERS\n")

            count = get_generation_count()

            if count is not None:
                generate_members(library, count)

        elif choice == "12":
            print("BORROW BOOK\n")

            member = select_member(library)

            if member is not None:
                book = select_book(library)

                if book is not None:
                    print("\nSelected Member:", member.name)
                    print("Selected Book:", book.title)

                    confirm = input(
                        "\nConfirm borrowing? (y/n): "
                    ).strip().lower()

                    if confirm == "y":
                        library.borrow_book(
                            member.member_id, book.isbn
                        )
                    else:
                        print("Borrowing cancelled!")

        elif choice == "13":
            print("RETURN BOOK\n")

            member = select_member(library)

            if member is not None:
                book = select_borrowed_book(library, member)

                if book is not None:
                    print("\nMember:", member.name)
                    print("Returning:", book.title)

                    confirm = input(
                        "\nConfirm return? (y/n): "
                    ).strip().lower()

                    if confirm == "y":
                        library.return_book(
                            member.member_id, book.isbn
                        )
                    else:
                        print("Return cancelled!")

        elif choice == "14":
            print("VIEW BORROWED BOOKS\n")

            member = select_member(library)

            if member is not None:
                library.view_borrowed_books(member.member_id)

        elif choice == "15":
            print("ADVANCED BOOK SEARCH\n")
            print("1. Search by Title")
            print("2. Search by Author")
            print("3. Search by Genre")
            print("4. Search by Availability")

            search_options = {
                "1": "title",
                "2": "author",
                "3": "genre",
                "4": "availability"
            }

            search_choice = input("\nChoose search type: ").strip()

            if search_choice not in search_options:
                print("Invalid search type!")

            else:
                search_type = search_options[search_choice]

                if search_type == "availability":
                    print("\nSEARCH BY AVAILABILITY")
                    print("1. Available Books")
                    print("2. Borrowed Books")

                    availability_choice = input(
                        "\nEnter your choice: "
                    ).strip()

                    if availability_choice == "1":
                        query = "available"
                    elif availability_choice == "2":
                        query = "borrowed"
                    else:
                        print("Invalid availability choice!")
                        query = None

                else:
                    query = input(
                        f"Enter {search_type} to search: "
                    ).strip()

                if query is not None:
                    if not query:
                        print("Search value cannot be empty!")

                    else:
                        results = linear_search(
                            library.books,
                            query,
                            search_type
                        )

                        if results:
                            display_paginated(
                                results,
                                f"SEARCH RESULTS - Found: {len(results)}",
                                lambda b: (
                                    f"{b.isbn} - {b.title} - "
                                    f"{b.author} - {b.genre} "
                                    f"[{'Available' if b.available else 'Borrowed'}]"
                                )
                            )
                            continue

                        else:
                            print("No matching books found!")


        elif choice == "16":
            print("BOOKS SORTED BY POPULARITY\n")

            sorted_books = sort_by_popularity(library.books)

            if not sorted_books:
                print("Library is empty!")
            else:
                for book in sorted_books:
                    print(
                        f"{book.isbn} - {book.title} - "
                        f"Borrowed {book.borrow_count} times"
                    )

        elif choice == "17":
            print("RESERVE BOOK\n")

            member = select_member(library)

            if member is not None:
                borrowed_books = [
                    book for book in library.books.values()
                    if not book.available
                    and book.isbn not in member.borrowed_books
                ]

                book = select_record(
                    borrowed_books,
                    "SELECT BOOK TO RESERVE",
                    lambda b: f"{b.isbn} - {b.title} - {b.author}",
                    lambda b: f"{b.isbn} {b.title} {b.author}"
                )

                if book is not None:
                    library.reserve_book(member.member_id, book.isbn)

        elif choice == "18":
            print("VIEW RESERVATIONS\n")

            books = [
                book for book in library.books.values()
                if not book.reservations.is_empty()
            ]

            book = select_record(
                books,
                "SELECT BOOK",
                lambda b: (
                    f"{b.isbn} - {b.title} "
                    f"({len(b.reservations.queue)} waiting)"
                ),
                lambda b: f"{b.isbn} {b.title}"
            )

            if book is not None:
                library.view_reservations(book.isbn)


        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

        print("-" * 50)
        input("\nPress Enter to return to the main menu...")


if __name__ == "__main__":
    main()
