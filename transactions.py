from db import connect_db
from datetime import date


# Issue a book
def issue_book():
    print("\n--- ISSUE BOOK ---")

    book_id = int(input("Enter book ID: "))
    member_id = int(input("Enter member ID: "))

    connection = connect_db()
    cursor = connection.cursor()

    # Check book availability
    query = "SELECT available_quantity FROM books WHERE book_id = %s"
    cursor.execute(query, (book_id,))

    book = cursor.fetchone()

    if book is None:
        print("Book not found.")

    elif book[0] <= 0:
        print("No copies available for issuing.")

    else:
        # Check whether member exists
        query = "SELECT member_id FROM members WHERE member_id = %s"
        cursor.execute(query, (member_id,))

        member = cursor.fetchone()

        if member is None:
            print("Member not found.")

        else:
            # Insert issue record
            query = """
            INSERT INTO issue_records
            (book_id, member_id, issue_date, status)
            VALUES (%s, %s, %s, %s)
            """

            values = (book_id, member_id, date.today(), "Issued")

            cursor.execute(query, values)

            # Reduce available quantity
            query = """
            UPDATE books
            SET available_quantity = available_quantity - 1
            WHERE book_id = %s
            """

            cursor.execute(query, (book_id,))

            connection.commit()

            print("Book issued successfully!")

    cursor.close()
    connection.close()

# Return a book
def return_book():
    print("\n--- RETURN BOOK ---")

    issue_id = int(input("Enter issue ID: "))

    connection = connect_db()
    cursor = connection.cursor()

    # Check issue record
    query = """
    SELECT book_id, status
    FROM issue_records
    WHERE issue_id = %s
    """

    cursor.execute(query, (issue_id,))

    record = cursor.fetchone()

    if record is None:
        print("Issue record not found.")

    elif record[1] == "Returned":
        print("This book has already been returned.")

    else:
        book_id = record[0]

        # Update issue record
        query = """
        UPDATE issue_records
        SET return_date = %s,
            status = 'Returned'
        WHERE issue_id = %s
        """

        cursor.execute(query, (date.today(), issue_id))

        # Increase available quantity
        query = """
        UPDATE books
        SET available_quantity = available_quantity + 1
        WHERE book_id = %s
        """

        cursor.execute(query, (book_id,))

        connection.commit()

        print("Book returned successfully!")

    cursor.close()
    connection.close()

# View issued books
def view_issued_books():
    print("\n--- ISSUE RECORDS ---")

    connection = connect_db()
    cursor = connection.cursor()

    query = """
    SELECT
        issue_records.issue_id,
        books.title,
        members.name,
        issue_records.issue_date,
        issue_records.return_date,
        issue_records.status
    FROM issue_records
    JOIN books
        ON issue_records.book_id = books.book_id
    JOIN members
        ON issue_records.member_id = members.member_id
    """

    cursor.execute(query)

    records = cursor.fetchall()

    if len(records) == 0:
        print("No issue records found.")

    else:
        for record in records:
            print("----------------------------")
            print("Issue ID:", record[0])
            print("Book Title:", record[1])
            print("Member Name:", record[2])
            print("Issue Date:", record[3])
            print("Return Date:", record[4])
            print("Status:", record[5])

    cursor.close()
    connection.close()

