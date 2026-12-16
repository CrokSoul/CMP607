
# Functions for selecting and displaying library records

PAGE_SIZE = 10

# Display records in pages of 10 items
def display_paginated(items, title, format_item):
    if not items:
        print("No records found!")
        input("\nPress Enter to return...")
        return

    page = 0

    while True:
        total_pages = (len(items) + PAGE_SIZE - 1) // PAGE_SIZE
        start = page * PAGE_SIZE
        end = start + PAGE_SIZE

        print("\n" + "-" * 50)
        print(title)
        print("-" * 50)

        for number, item in enumerate(items[start:end], start + 1):
            print(f"{number}. {format_item(item)}")

        print(f"\nPage {page + 1} of {total_pages}")
        print("-" * 50)
        print("N = Next | P = Previous | Q = Back")

        choice = input("\nYour choice: ").strip().lower()

        if choice == "n":
            if page < total_pages - 1:
                page += 1
            else:
                print("This is the last page!")

        elif choice == "p":
            if page > 0:
                page -= 1
            else:
                print("This is the first page!")

        elif choice == "q":
            return

        else:
            print("Invalid choice!")


# Allow the user to search and select a record from a list
def select_record(items, title, format_item, search_text):
    if not items:
        print("No records available!")
        return None

    filtered_items = items
    page = 0

    while True:
        total_pages = max(
            1, (len(filtered_items) + PAGE_SIZE - 1) // PAGE_SIZE
        )

        start = page * PAGE_SIZE
        end = start + PAGE_SIZE

        print("\n" + "-" * 50)
        print(title)
        print("-" * 50)

        if filtered_items:
            for number, item in enumerate(
                filtered_items[start:end], start + 1
            ):
                print(f"{number}. {format_item(item)}")
        else:
            print("No matching records!")

        print(f"\nPage {page + 1} of {total_pages}")
        print("-" * 50)
        print("Number = Select | S = Search")
        print("N = Next | P = Previous | Q = Back")

        choice = input("\nYour choice: ").strip().lower()

        if choice == "q":
            return None

        elif choice == "s":
            query = input("Search: ").strip().lower()

            filtered_items = [
                item for item in items
                if query in search_text(item).lower()
            ]

            page = 0

        elif choice == "n":
            if page < total_pages - 1:
                page += 1
            else:
                print("This is the last page!")

        elif choice == "p":
            if page > 0:
                page -= 1
            else:
                print("This is the first page!")

        elif choice.isdigit():
            index = int(choice) - 1

            if 0 <= index < len(filtered_items):
                return filtered_items[index]

            print("Invalid record number!")

        else:
            print("Invalid choice!")


# Show registered members and let the user select one
def select_member(library):
    members = list(library.members.values())

    return select_record(
        members,
        "SELECT MEMBER",
        lambda m: f"{m.member_id} - {m.name}",
        lambda m: f"{m.member_id} {m.name}"
    )


# Show available books and let the user select one
def select_book(library):
    books = [
        book for book in library.books.values()
        if book.available
    ]

    return select_record(
        books,
        "SELECT AVAILABLE BOOK",
        lambda b: f"{b.isbn} - {b.title} - {b.author}",
        lambda b: f"{b.isbn} {b.title} {b.author} {b.genre}"
    )


# Show the books borrowed by a member and let the user select one
def select_borrowed_book(library, member):
    if not member.borrowed_books:
        print("\n" + "-" * 50)
        print(f"{member.name} has no borrowed books!")
        print("There are no books to return.")
        print("-" * 50)
        return None

    books = [
        library.books[isbn]
        for isbn in member.borrowed_books
        if isbn in library.books
    ]

    return select_record(
        books,
        f"BORROWED BOOKS - {member.name}",
        lambda b: f"{b.isbn} - {b.title} - {b.author}",
        lambda b: f"{b.isbn} {b.title} {b.author}"
    )


# Display all library books with pagination
def show_all_books(library):
    books = list(library.books.values())

    display_paginated(
        books,
        f"ALL BOOKS - Total: {len(books)}",
        lambda b: (
            f"{b.isbn} - {b.title} - {b.author} "
            f"[{'Available' if b.available else 'Borrowed'}]"
        )
    )


# Display all registered members with pagination
def show_all_members(library):
    members = list(library.members.values())

    display_paginated(
        members,
        f"ALL MEMBERS - Total: {len(members)}",
        lambda m: f"{m.member_id} - {m.name}"
    )
