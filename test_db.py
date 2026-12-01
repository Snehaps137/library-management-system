from db import connect_db

connection = connect_db()

if connection:
    print("Database connected successfully!")

    connection.close()