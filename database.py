import os
import mysql.connector
from mysql.connector import Error

def create_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password=os.getenv("DB_PASSWORD"),
            database="course_registration_system"
        )
        if connection.is_connected():
            print("Successfully connected to MYSQL!")
            return connection
    except Error as e:
        print("Error connecting to MySQL:",e)
        return None
    return None
    
if __name__ == "__main__":
    connection = create_connection()
    if connection:
        connection.close()
        print("Database connection closed.")
