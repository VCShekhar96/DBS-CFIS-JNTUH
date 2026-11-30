
import sqlite3

DATABASE = "mac_database.db"


def connect_db():
    return sqlite3.connect(DATABASE)


def initialize_database():
    conn = connect_db()
    cursor = conn.cursor()

    # Create users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            clearance_level INTEGER NOT NULL
        )
    """)

    # Create classified documents table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            doc_id INTEGER PRIMARY KEY AUTOINCREMENT,
            doc_name TEXT UNIQUE NOT NULL,
            classification INTEGER NOT NULL,
            content TEXT NOT NULL
        )
    """)

    # Create security audit log
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS audit_log (
            log_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            action TEXT,
            document TEXT,
            result TEXT
        )
    """)

    # Insert sample users
    users = [
        ("public_user", 1),
        ("conf_user", 2),
        ("secret_user", 3),
        ("top_secret_user", 4)
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO users (username, clearance_level)
        VALUES (?, ?)
    """, users)

    # Insert sample classified documents
    documents = [
        ("Public_Report", 1, "This is public information."),
        ("Confidential_Report", 2, "This is confidential information."),
        ("Secret_Report", 3, "This is secret information."),
        ("Top_Secret_Report", 4, "This is top secret information.")
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO documents
        (doc_name, classification, content)
        VALUES (?, ?, ?)
    """, documents)

    conn.commit()
    conn.close()

    print("Database initialized successfully!")


if __name__ == "__main__":
    initialize_database()
