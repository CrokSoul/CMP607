# NCL-Coll Library Management System

# Project Overview
This project was developed for the CMP607 Data Structures and Algorithms module.
The main aim of this project is to create a simple Library Management System using Python and demonstrate how different data structures and algorithms can be used to manage books and library members efficiently.
The system allows users to add, search, update and remove books, register library members, borrow and return books, and make reservations.
I also implemented random data generation and performance testing to analyse how different algorithms perform with larger amounts of data.


# Features
The system includes the following features:
**Book Management** – Add, view, search, update and remove books.
**Member Management** – Register, view, search and remove library members.
**Borrowing System** – Borrow and return books and check their availability.
**Reservation Queue** – Reserve borrowed books using a FIFO queue.
**Advanced Search** – Search books by title, author, genre or availability.
**Sorting** – Sort books by popularity based on how many times they have been borrowed.
**Random Data Generation** – Generate a chosen number of books and members for testing.
**Pagination** – Display large lists of records across multiple pages.
**Performance Testing** – Measure the execution time of different algorithms.


# Data Structures
I used three main data structures in this project.

**Dictionary**
Dictionaries are used to store books and library members using their unique IDs as keys. This allows fast searching, adding and removing records.
Dictionary lookup has an average time complexity of O(1).

**List**
Lists are used to store borrowed books for each member and to collect search results.
For example, when a member borrows a book, its Book ID is added to their borrowed books list.

**Deque**
I used `collections.deque` to implement the reservation queue.
The queue follows the First In, First Out (FIFO) principle. When a borrowed book is returned, the first member in the queue receives the book.
The `append()` and `popleft()` operations have a time complexity of O(1).


# Algorithms
The system uses several algorithms:
**Dictionary Lookup – O(1) average:** Used to search for books and members using their IDs.
**Linear Search – O(n):** Used to search books by title, author, genre and availability.
**Python sorted() – O(n log n) worst case:** Used to sort books by popularity.
**Deque append() – O(1):** Used to add a member to the reservation queue.
**Deque popleft() – O(1):** Used to remove the first member from the queue.

I chose these algorithms because they are suitable for the operations performed by the library system.


# Project Structure
`library.py` - Main program, library operations and console menu
`book.py` - Book class and book attributes
`member.py` - Member class and borrowed books list
`generator.py` - Generates random books and members
`menu_helpers.py` - Handles record selection, searching within lists and pagination
`search_book.py` - Linear search and popularity sorting
`reservation.py` - FIFO reservation queue using deque
`performance_test.py` | Measures the execution time of algorithms
`README.md` - Project information and instructions


# How to Run the Program
The program requires Python 3.

1. Download or clone the project from GitHub.
2. Open the project folder in VS Code or a terminal.
3. Run the following command: `python3 library.py`
4. The main menu will appear in the terminal.
5. Enter the number of the operation you want to perform.

The program uses a console-based interface, so no additional graphical interface is required.


# Random Data Generation
The system allows users to generate random books and members.
For example, users can generate 100, 1,000 or 10,000 books to test how the system performs with different amounts of data.
Generated books and members receive unique IDs, such as `B0001` for books and `M0001` for members.
This feature is useful for testing search algorithms without manually adding large numbers of records.


# Performance Testing
I created a separate `performance_test.py` file to measure the execution time of different operations.

The tests include:
- Dictionary Lookup
- Linear Search
- Python `sorted()`
- Deque `append()`
- Deque `popleft()`

The default input sizes are 10, 100, 1,000, 10,000 and 100,000 elements.
The program uses `time.perf_counter()` and repeated measurements to calculate execution times in microseconds.
To run the performance tests, use: `python3 performance_test.py`

The results can be used to compare actual execution times with theoretical Big-O complexity.


# Data Storage
This project does not use a database, CSV files or any other persistent data storage.
All books, members and reservations are stored in memory while the program is running.
When the program is closed, all generated and manually added data is lost.
This is intentional because the main focus of the project is to demonstrate data structures, algorithms and their performance rather than database management.