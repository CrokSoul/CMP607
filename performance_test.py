import time
import random
from collections import deque

DEFAULT_SIZES = [10, 100, 1000, 10000, 100000]
REPETITIONS = 100


# Calculate average execution time
def measure_time(operation):
    total_time = 0

    for _ in range(REPETITIONS):
        start = time.perf_counter()
        operation()
        end = time.perf_counter()

        total_time += end - start

    return (total_time / REPETITIONS) * 1000000


# Test dictionary lookup
def test_dictionary_lookup(size):
    books = {i: f"Book {i}" for i in range(size)}
    target = size - 1

    def lookup():
        return books[target]

    return measure_time(lookup)


# Test linear search
def test_linear_search(size):
    books = list(range(size))
    target = size - 1

    def search():
        for book in books:
            if book == target:
                return book

    return measure_time(search)


# Test Python sorting
def test_sorted(size):
    books = list(range(size))
    random.shuffle(books)

    def sort():
        return sorted(books)

    return measure_time(sort)


# Test adding an item to the queue
def test_deque_append(size):
    reservations = deque(range(size))

    def append_item():
        reservations.append(size)

    return measure_time(append_item)


# Test removing an item from the queue
def test_deque_popleft(size):
    total_time = 0

    for _ in range(REPETITIONS):
        reservations = deque(range(size))

        start = time.perf_counter()
        reservations.popleft()
        end = time.perf_counter()

        total_time += end - start

    return (total_time / REPETITIONS) * 1000000


# Run all performance tests
def run_tests(sizes):
    print("\nPERFORMANCE TEST RESULTS")
    print("Average execution time in microseconds (us)")
    print(f"Repetitions: {REPETITIONS}\n")

    print(
        f"{'Size':<10}"
        f"{'Dictionary':>15}"
        f"{'Linear Search':>18}"
        f"{'Sorted':>15}"
        f"{'Append':>15}"
        f"{'Popleft':>15}"
    )

    print("-" * 88)

    for size in sizes:
        dictionary_time = test_dictionary_lookup(size)
        linear_time = test_linear_search(size)
        sorted_time = test_sorted(size)
        append_time = test_deque_append(size)
        popleft_time = test_deque_popleft(size)

        print(
            f"{size:<10}"
            f"{dictionary_time:>15.4f}"
            f"{linear_time:>18.4f}"
            f"{sorted_time:>15.4f}"
            f"{append_time:>15.4f}"
            f"{popleft_time:>15.4f}"
        )


# Display the main menu
def main():
    while True:
        print("\n===== PERFORMANCE TESTING =====")
        print("1. Run default tests")
        print("2. Enter custom input sizes")
        print("3. Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            run_tests(DEFAULT_SIZES)

        elif choice == "2":
            try:
                user_input = input(
                    "Enter sizes separated by commas: "
                )

                sizes = [
                    int(value.strip())
                    for value in user_input.split(",")
                ]

                if any(size <= 0 for size in sizes):
                    print("Sizes must be greater than zero.")
                    continue

                run_tests(sizes)

            except ValueError:
                print("Please enter valid numbers.")

        elif choice == "3":
            print("Performance testing finished.")
            break

        else:
            print("Invalid option. Try again.")


# Start the program
if __name__ == "__main__":
    main()