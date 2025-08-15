# MySQLServer.py

import mysql.connector
from mysql.connector import Error

def create_database():
    try:
        # Connect to MySQL server (assumes localhost, root user)
        connection = mysql.connector.connect(
            host='localhost',
            user='root',  # Change if needed
            password=''   # Add your password
        )

        if connection.is_connected():
            cursor = connection.cursor()
            cursor.execute("CREATE DATABASE IF NOT EXISTS alx_book_store")
            print("Database 'alx_book_store' created successfully!")

    except Error as e:
        print(f"Error: {e}")

    finally:
        # Close connections
        if connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == "__main__":
    create_database()