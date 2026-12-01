from transactions import issue_book, return_book, view_issued_books

while True:
    print("\n===== TRANSACTION MANAGEMENT =====")
    print("1. Issue Book")
    print("2. Return Book")
    print("3. View Issue Records")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        issue_book()

    elif choice == "2":
        return_book()

    elif choice == "3":
        view_issued_books()

    elif choice == "4":
        print("Exiting transaction management.")
        break

    else:
        print("Invalid choice.")