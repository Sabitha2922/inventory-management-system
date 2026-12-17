import mysql.connector

def create_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="inventory_app",
        password="your_password_here",
        database="inventory_db"
    )

    if connection.is_connected():
        print("Successfully connected to MySQL!")

    return connection


