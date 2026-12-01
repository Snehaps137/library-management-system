import mysql.connector

def connect_db():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Test@12345",
        database="library_db"
    )

    return connection