# Course Registration System

A desktop application for managing students, courses and course registrations, built with Python, CustomTkinter and SQLite.

## Features

**Students**
- Add, update, delete and clear the form
- Search by Student ID or full name

**Courses**
- Add, update, delete and clear the form
- Search by course code or name

**Registrations**
- Register a student for a course by semester and academic year
- Search by Student ID or course code
- Cancel a registration

**Validation**
- Required fields are checked before saving
- Duplicate records are blocked, including registering the same student for the same course twice in one semester and year
- Deletions and cancellations ask for confirmation
- Success, warning and "not found" messages guide the user
- A Student ID cannot be changed while the student has registrations

> Deleting a student or course also deletes its registrations.

## Requirements

- Python 3 with Tkinter
- CustomTkinter
- SQLite (included with Python)

## Installation and Running

```bash
git clone https://github.com/Sudeys-Nesru/Course-Registration-System.git
cd Course-Registration-System
pip install customtkinter
python main.py
```

Run the command from the project folder so the app can find its icon. The `.ico` window icon is intended for Windows.

The database `course_registration.db` is created automatically if it does not exist.

## How to Use

1. Open **Students** and add a student.
2. Open **Courses** and add a course.
3. Open **Registration**, select the student, course, semester and academic year, then click **Register Student**.

## Project Structure

| File | Purpose |
|---|---|
| `main.py` | Starts the application |
| `student_gui.py` | User interface and application logic |
| `database.py` | SQLite connection and table creation |
| `student_function.py` | Student input validation |
| `course_registration.db` | SQLite database |
| `course_registration_icon.ico` | Window icon |

## Database Tables

- **students:** student ID, full name, department, year of study
- **courses:** course code, course name, department (college), credit hours
- **registrations:** registration ID, student ID, course code, semester, academic year, registration date

## Group Members

| Name | ID |
|---|---|
| ASER ENGDASEW |0222/18 | 
| GASHAW BELAYHUNE|0732/18 | 
| EYUAL FIKRE|0651/18 | 
| TAMIRAT SIRANE |1584/18 | 
| SUDEYS NESRU |1555/18 | 
