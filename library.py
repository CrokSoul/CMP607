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


def main():
    library = Library()

    while True:
        print("\n===== NCL-Coll Library =====")
        print("1. Add Book")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Remove Book")
        print("5. Update Book")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            title = input("Enter title: ")
            author = input("Enter author: ")
            isbn = input("Enter ISBN: ")
            genre = input("Enter genre: ")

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
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()