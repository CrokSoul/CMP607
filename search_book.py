
# Search books using Linear Search
def linear_search(books, query, search_type):
    results = []
    query = query.lower().strip()

    for book in books.values():
        if search_type == "title":
            value = book.title.lower()
        elif search_type == "author":
            value = book.author.lower()
        elif search_type == "genre":
            value = book.genre.lower()
        elif search_type == "availability":
            value = "available" if book.available else "borrowed"
        else:
            return []

        if query in value:
            results.append(book)

    return results


# Sort books by the number of times they were borrowed
def sort_by_popularity(books):
    return sorted(
        books.values(),
        key=lambda book: book.borrow_count,
        reverse=True
    )
