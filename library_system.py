"""Menu-driven Library Management System."""


def find_book(collection, title):
    """Return matching book title (case-insensitive) or None."""
    target = title.strip().lower()
    for book in collection:
        if book.lower() == target:
            return book
    return None


def view_books(books):
    """Display all currently available books."""
    if not books:
        print("No books currently available in the library.")
        return
    print("Available Books:", books)


def add_book(books):
    """Add a new book to the library collection."""
    name = input("Enter Book Name to add: ").strip()
    if not name:
        print("Book name cannot be empty.")
        return
    if find_book(books, name):
        print(f"'{name}' is already in the library.")
        return
    books.append(name)
    print(f"Book '{name}' added successfully.")


def borrow_book(books, borrowed):
    """Borrow an available book if present."""
    name = input("Enter Book Name to borrow: ").strip()
    match = find_book(books, name)
    if not match:
        print("Book not available or not found.")
        return
    books.remove(match)
    borrowed.append(match)
    print(f"Book '{match}' borrowed successfully.")


def return_book(books, borrowed):
    """Return a borrowed book back to the library."""
    name = input("Enter Book Name to return: ").strip()
    if not name:
        print("Book name cannot be empty.")
        return
    match = find_book(borrowed, name)
    if match:
        borrowed.remove(match)
        books.append(match)
        print(f"Book '{match}' returned successfully.")
        return
    if find_book(books, name):
        print(f"'{name}' is already in the library.")
        return
    books.append(name)
    print(f"Book '{name}' added back to the library.")


def main():
    books = ["Python Basics", "Data Structures", "Algorithms"]
    borrowed = []

    while True:
        print("\n----- Library Menu -----")
        print("1. View Books")
        print("2. Add Book")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            view_books(books)
        elif choice == "2":
            add_book(books)
        elif choice == "3":
            borrow_book(books, borrowed)
        elif choice == "4":
            return_book(books, borrowed)
        elif choice == "5":
            print("Exiting Library Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
