from db import connect_db


# Register a new member
def add_member():
    print("\n--- REGISTER MEMBER ---")

    name = input("Enter member name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    connection = connect_db()
    cursor = connection.cursor()

    query = """
    INSERT INTO members (name, phone, email)
    VALUES (%s, %s, %s)
    """

    values = (name, phone, email)

    cursor.execute(query, values)
    connection.commit()

    print("Member registered successfully!")
    print("Member ID:", cursor.lastrowid)

    cursor.close()
    connection.close()


# View all members
def view_members():
    print("\n--- MEMBER LIST ---")

    connection = connect_db()
    cursor = connection.cursor()

    query = "SELECT * FROM members"

    cursor.execute(query)

    members = cursor.fetchall()

    if len(members) == 0:
        print("No members found.")

    else:
        for member in members:
            print("----------------------------")
            print("Member ID:", member[0])
            print("Name:", member[1])
            print("Phone:", member[2])
            print("Email:", member[3])

    cursor.close()
    connection.close()