
import sqlite3

# https://notes.io/eKxfb

# STEP 1: Connect to database
connection = sqlite3.connect("college.db")
cursor = connection.cursor()

# STEP 2: Create student table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department TEXT NOT NULL
)
""")
connection.commit()

# STEP 3: Define users and permissions
users = {
    "admin": {
        "password": "admin123",
        "permissions": ["READ", "INSERT", "UPDATE", "DELETE"]
    },
    "faculty": {
        "password": "faculty123",
        "permissions": ["READ", "INSERT", "UPDATE"]
    },
    "student": {
        "password": "student123",
        "permissions": ["READ"]
    },
    "guest": {
        "password": "guest123",
        "permissions": []
    }
}

# STEP 4: Authentication
def authenticate(username, password):
    if username in users and users[username]["password"] == password:
        print("\nLogin successful!")
        return True

    print("\nInvalid username or password!")
    return False

# STEP 5: Permission checking
def check_permission(username, operation):
    permissions = users[username]["permissions"]

    if operation in permissions:
        print("Access Granted!")
        return True

    print("Access Denied! Permission not available.")
    return False

# STEP 6: Database operations

def read_records(username):
    if check_permission(username, "READ"):
        cursor.execute("SELECT * FROM students")
        records = cursor.fetchall()

        print("\nStudent Records:")
        for record in records:
            print(record)

        if not records:
            print("No student records found.")

def insert_record(username):
    if check_permission(username, "INSERT"):
        name = input("Enter student name: ")
        department = input("Enter department: ")

        cursor.execute(
            "INSERT INTO students (name, department) VALUES (?, ?)",
            (name, department)
        )

        connection.commit()
        print("Record inserted successfully!")

def update_record(username):
    if check_permission(username, "UPDATE"):
        try:
            student_id = int(input("Enter student ID: "))
        except ValueError:
            print("Please enter a valid ID.")
            return

        new_department = input("Enter new department: ")

        cursor.execute(
            "UPDATE students SET department = ? WHERE id = ?",
            (new_department, student_id)
        )

        connection.commit()

        if cursor.rowcount:
            print("Record updated successfully!")
        else:
            print("Student ID not found.")

def delete_record(username):
    if check_permission(username, "DELETE"):
        try:
            student_id = int(input("Enter student ID: "))
        except ValueError:
            print("Please enter a valid ID.")
            return

        cursor.execute(
            "DELETE FROM students WHERE id = ?",
            (student_id,)
        )

        connection.commit()

        if cursor.rowcount:
            print("Record deleted successfully!")
        else:
            print("Student ID not found.")

# STEP 7: Main program
try:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if authenticate(username, password):

        while True:
            print("\n===== DATABASE SECURITY SYSTEM =====")
            print("1. Read Records")
            print("2. Insert Record")
            print("3. Update Record")
            print("4. Delete Record")
            print("5. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                read_records(username)

            elif choice == "2":
                insert_record(username)

            elif choice == "3":
                update_record(username)

            elif choice == "4":
                delete_record(username)

            elif choice == "5":
                print("Exiting system...")
                break

            else:
                print("Invalid choice!")

finally:
    connection.close()
    print("Database connection closed.")
