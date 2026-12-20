import sqlite3
import os

def create_connection():
    try:        
        #get the folder where this python file is located
        folder_path = os.path.dirname(os.path.abspath(__file__))

        #create the database file in the project folder
        database_path = os.path.join(
            folder_path,
            "course_registration.db"
        )
        #connect to the sqlite database
        connection = sqlite3.connect(database_path)

        #enable foreign key
        connection.execute("PRAGMA foreign_keys = ON")

        #create the students table 
        connection.execute("""
                            CREATE TABLE IF NOT EXISTS students (
                            student_id TEXT PRIMARY KEY,
                            full_name TEXT NOT NULL,
                            department TEXT NOT NULL,
                            year_of_study INTEGER NOT NULL
                            )
                        """)
        #create the course table
        connection.execute(
            """
                    CREATE TABLE IF NOT EXISTS courses (
                        course_code TEXT PRIMARY KEY,
                        course_name TEXT NOT NULL,
                        department TEXT NOT NULL,
                        credit_hours INTEGER NOT NULL
                    )
            """
        )
        #create the registration table
        connection.execute(
            """
                CREATE TABLE IF NOT EXISTS registrations (
                     registration_id INTEGER PRIMARY KEY AUTOINCREMENT,
                     student_id TEXT NOT NULL,
                     course_code TEXT NOT NULL,
                     semester TEXT NOT NULL,
                     academic_year TEXT NOT NULL,
                     registration_date TEXT DEFAULT CURRENT_TIMESTAMP,
                     FOREIGN KEY (student_id) REFERENCES students(student_id),
                     FOREIGN KEY (course_code) REFERENCES courses(course_code)
                )
            """
        )
        connection.commit()
        print("Successfully connected to SQLite!")
        return connection
    except sqlite3.Error as e:
        print("Error connecting to SQLite:",e)
        return None

if __name__ == "__main__":
    connection = create_connection()
    if connection:
        connection.close()
        print("Database connection closed.")




