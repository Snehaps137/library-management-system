from db import connect_db


# Add a new book
def add_book():
    print("\n--- ADD BOOK ---")

    title = input("Enter book title: ")
    author = input("Enter author name: ")
    category = input("Enter category: ")
    quantity = int(input("Enter quantity: "))

    connection = connect_db()
    cursor = connection.cursor()

    query = """
    INSERT INTO books
    (title, author, category, total_quantity, available_quantity)
    VALUES (%s, %s, %s, %s, %s)
    """

    values = (title, author, category, quantity, quantity)

    cursor.execute(query, values)
    connection.commit()

    print("Book added successfully!")

    cursor.close()
    connection.close()


# View all books
def view_books():
    print("\n--- BOOK LIST ---")

    connection = connect_db()
    cursor = connection.cursor()

    query = "SELECT * FROM books"

    cursor.execute(query)

    books = cursor.fetchall()

    if len(books) == 0:
        print("No books found.")

    else:
        for book in books:
            print("--------------------------------")
            print("Book ID:", book[0])
            print("Title:", book[1])
            print("Author:", book[2])
            print("Category:", book[3])
            print("Total Quantity:", book[4])
            print("Available Quantity:", book[5])

    cursor.close()
    connection.close()

# Search book
def search_book():
    print("\n--- SEARCH BOOK ---")

    keyword = input("Enter book title to search: ")

    connection = connect_db()
    cursor = connection.cursor()

    query = "SELECT * FROM books WHERE title LIKE %s"

    cursor.execute(query, ("%" + keyword + "%",))

    books = cursor.fetchall()

    if len(books) == 0:
        print("Book not found.")

    else:
        for book in books:
            print("-----------------------------")
            print("Book ID:", book[0])
            print("Title:", book[1])
            print("Author:", book[2])
            print("Category:", book[3])
            print("Total Quantity:", book[4])
            print("Available Quantity:", book[5])

    cursor.close()
    connection.close()

# Update book
def update_book():
    print("\n--- UPDATE BOOK ---")

    book_id = int(input("Enter book ID to update: "))

    connection = connect_db()
    cursor = connection.cursor()

    # Get the existing book details
    query = """
    SELECT total_quantity, available_quantity
    FROM books
    WHERE book_id = %s
    """

    cursor.execute(query, (book_id,))

    book = cursor.fetchone()

    if book is None:
        print("Book not found.")

    else:
        old_total = book[0]
        old_available = book[1]

        issued_count = old_total - old_available

        print("Enter new book details")

        title = input("Enter new title: ")
        author = input("Enter new author: ")
        category = input("Enter new category: ")
        new_quantity = int(input("Enter new total quantity: "))

        if new_quantity < issued_count:
            print("Cannot reduce quantity. Some books are currently issued.")

        else:
            new_available = new_quantity - issued_count

            query = """
            UPDATE books
            SET title = %s,
                author = %s,
                category = %s,
                total_quantity = %s,
                available_quantity = %s
            WHERE book_id = %s
            """

            values = (
                title,
                author,
                category,
                new_quantity,
                new_available,
                book_id
            )

            cursor.execute(query, values)
            connection.commit()

            print("Book updated successfully!")

    cursor.close()
    connection.close()

# Delete book
def delete_book():
    print("\n--- DELETE BOOK ---")

    book_id = int(input("Enter book ID to delete: "))

    connection = connect_db()
    cursor = connection.cursor()

    # Check if book exists
    cursor.execute(
        "SELECT * FROM books WHERE book_id = %s",
        (book_id,)
    )

    book = cursor.fetchone()

    if book is None:
        print("Book not found.")

    else:
        # Check if book has issue records
        cursor.execute(
            "SELECT * FROM issue_records WHERE book_id = %s",
            (book_id,)
        )

        records = cursor.fetchall()

        if len(records) > 0:
            print("Cannot delete this book because it has issue history.")

        else:
            confirm = input("Are you sure you want to delete? (yes/no): ")

            if confirm.lower() == "yes":
                cursor.execute(
                    "DELETE FROM books WHERE book_id = %s",
                    (book_id,)
                )

                connection.commit()

                print("Book deleted successfully!")

            else:
                print("Deletion cancelled.")

    cursor.close()
    connection.close()