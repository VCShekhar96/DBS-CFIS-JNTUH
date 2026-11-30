
from database import connect_db


def view_database():

    conn = connect_db()
    cursor = conn.cursor()

    print("\n========== USERS ==========")

    cursor.execute("SELECT * FROM users")

    for row in cursor.fetchall():
        print(row)

    print("\n========== DOCUMENTS ==========")

    cursor.execute("SELECT * FROM documents")

    for row in cursor.fetchall():
        print(row)

    print("\n========== AUDIT LOG ==========")

    cursor.execute("SELECT * FROM audit_log")

    for row in cursor.fetchall():
        print(row)

    conn.close()


if __name__ == "__main__":
    view_database()

