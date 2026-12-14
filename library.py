
import os
import subprocess

from book import Book
from member import Member
from generator import generate_books, generate_members


class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

        self.next_book_id = 1
        self.next_member_id = 1

    # Book Management

    def add_book(self, book):
        if book.isbn in self.books:
            print("Book already exists!")
        else:
            self.books[book.isbn] = book
            print("Book added successfully!")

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

    def search_book(self, isbn):
        if isbn in self.books:
            book = self.books[isbn]
            print("Found:", book.title, "-", book.author)
        else:
            print("Book not found!")

    def remove_book(self, isbn):
        if isbn not in self.books:
            print("Book not found!")
            return

        if not self.books[isbn].available:
            print("Borrowed books cannot be removed!")
            return

        del self.books[isbn]
        print("Book removed successfully!")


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

    def add_member(self, member):
        if member.member_id in self.members:
            print("Member already exists!")
        else:
            self.members[member.member_id] = member
            print("Member added successfully!")

    def view_members(self):
        if not self.members:
            print("No members registered!")
            return

        print(f"Total members: {len(self.members)}\n")

        for member in self.members.values():
            print(member.member_id, "-", member.name)

    def search_member(self, member_id):
        if member_id in self.members:
            member = self.members[member_id]
            print("Found:", member.member_id, "-", member.name)
        else:
            print("Member not found!")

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

        print(f"Book '{book.title}' borrowed successfully by {member.name}!")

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

def clear_screen():
    if os.name == "nt":
        subprocess.run("cls", shell=True, check=False)
    else:
        subprocess.run(["clear"], check=False)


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
            print("ALL BOOKS\n")
            library.view_books()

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
            print("ALL MEMBERS\n")
            library.view_members()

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

            member_id = input("Enter Member ID: ").strip()
            isbn = input("Enter Book ID: ").strip()

            library.borrow_book(member_id, isbn)

        elif choice == "13":
            print("RETURN BOOK\n")

            member_id = input("Enter Member ID: ").strip()
            isbn = input("Enter Book ID: ").strip()

            library.return_book(member_id, isbn)

        elif choice == "14":
            print("VIEW BORROWED BOOKS\n")

            member_id = input("Enter Member ID: ").strip()
            library.view_borrowed_books(member_id)


        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")

        print("-" * 50)
        input("\nPress Enter to return to the main menu...")


if __name__ == "__main__":
    main()
