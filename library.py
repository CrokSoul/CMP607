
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
    display_paginated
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

# Remove a book if it is not currently borrowed
    def remove_book(self, isbn):
        if isbn not in self.books:
            print("Book not found!")
            return

        if not self.books[isbn].available:
            print("Borrowed books cannot be removed!")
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

# Remove a member if they have no borrowed books
    def remove_member(self, member_id):
        if member_id not in self.members:
            print("Member not found!")
            return

        member = self.members[member_id]

        if member.borrowed_books:
            print("Cannot remove member with borrowed books!")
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

# Return a borrowed book and make it available again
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
        book.available = True

        print(f"Book '{book.title}' returned successfully!")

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

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

        print("-" * 50)
        input("\nPress Enter to return to the main menu...")


if __name__ == "__main__":
    main()
