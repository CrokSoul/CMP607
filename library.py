
from member import Member


class Book:
    def __init__(self, title, author, isbn, genre):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.genre = genre
        self.available = True


class Library:
    def __init__(self):
        self.books = {}
        self.members = {}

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

        for book in self.books.values():
            print(book.isbn, "-", book.title, "-", book.author)

    def search_book(self, isbn):
        if isbn in self.books:
            book = self.books[isbn]
            print("Found:", book.title, "-", book.author)
        else:
            print("Book not found!")

    def remove_book(self, isbn):
        if isbn in self.books:
            del self.books[isbn]
            print("Book removed successfully!")
        else:
            print("Book not found!")

    def update_book(self, isbn):
        if isbn not in self.books:
            print("Book not found!")
            return

        book = self.books[isbn]

        print("Leave blank to keep current information.")

        title = input("New title: ")
        author = input("New author: ")
        genre = input("New genre: ")

        if title:
            book.title = title

        if author:
            book.author = author

        if genre:
            book.genre = genre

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


def main():
    library = Library()

    while True:
        print("\n===== NCL-Coll Library =====")
        print("1. Add Book")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Remove Book")
        print("5. Update Book")
        print("6. Register Member")
        print("7. View Members")
        print("8. Search Member")
        print("9. Remove Member")
        print("10. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("Enter title: ")
            author = input("Enter author: ")
            isbn = input("Enter ISBN: ")
            genre = input("Enter genre: ")

            if not title.strip() or not author.strip() or not isbn.strip() or not genre.strip():
                print("All book fields are required!")
            else:
                book = Book(title, author, isbn, genre)
                library.add_book(book)

        elif choice == "2":
            library.view_books()

        elif choice == "3":
            isbn = input("Enter ISBN: ")
            library.search_book(isbn)

        elif choice == "4":
            isbn = input("Enter ISBN: ")
            library.remove_book(isbn)

        elif choice == "5":
            isbn = input("Enter ISBN: ")
            library.update_book(isbn)

        elif choice == "6":
            member_id = input("Enter Member ID: ")
            name = input("Enter Member Name: ")

            if not member_id.strip() or not name.strip():
                print("Member ID and name cannot be empty!")
            else:
                member = Member(member_id, name)
                library.add_member(member)

        elif choice == "7":
            library.view_members()

        elif choice == "8":
            member_id = input("Enter Member ID: ")
            library.search_member(member_id)

        elif choice == "9":
            member_id = input("Enter Member ID: ")
            library.remove_member(member_id)

        elif choice == "10":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
