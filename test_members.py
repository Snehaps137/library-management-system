from members import add_member, view_members

while True:
    print("\n===== MEMBER MANAGEMENT =====")
    print("1. Register Member")
    print("2. View Members")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_member()

    elif choice == "2":
        view_members()

    elif choice == "3":
        print("Exiting member management.")
        break

    else:
        print("Invalid choice.")