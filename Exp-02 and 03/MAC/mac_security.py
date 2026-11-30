
import sqlite3
from database import connect_db


def get_user_level(username):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT clearance_level FROM users WHERE username = ?",
        (username,)
    )

    result = cursor.fetchone()
    conn.close()

    if result is None:
        return None

    return result[0]


def get_document_level(document):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT classification FROM documents WHERE doc_name = ?",
        (document,)
    )

    result = cursor.fetchone()
    conn.close()

    if result is None:
        return None

    return result[0]


def log_action(username, action, document, result):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO audit_log
        (username, action, document, result)
        VALUES (?, ?, ?, ?)
    """, (username, action, document, result))

    conn.commit()
    conn.close()


# NO READ UP
def read_document(username, document):
    user_level = get_user_level(username)
    doc_level = get_document_level(document)

    if user_level is None or doc_level is None:
        print("ACCESS DENIED: Invalid user or document.")
        log_action(username, "READ", document, "DENIED")
        return None

    if user_level >= doc_level:
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT content FROM documents WHERE doc_name = ?",
            (document,)
        )

        result = cursor.fetchone()
        conn.close()

        print("ACCESS GRANTED: Read successful.")
        print("Document Content:", result[0])

        log_action(username, "READ", document, "GRANTED")
        return result[0]

    else:
        print("ACCESS DENIED: No Read Up rule violated.")
        log_action(username, "READ", document, "DENIED")
        return None


# NO WRITE DOWN
def write_document(username, document, new_content):
    user_level = get_user_level(username)
    doc_level = get_document_level(document)

    if user_level is None or doc_level is None:
        print("ACCESS DENIED: Invalid user or document.")
        log_action(username, "WRITE", document, "DENIED")
        return False

    if user_level <= doc_level:
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE documents
            SET content = ?
            WHERE doc_name = ?
        """, (new_content, document))

        conn.commit()
        conn.close()

        print("ACCESS GRANTED: Write successful.")
        log_action(username, "WRITE", document, "GRANTED")
        return True

    else:
        print("ACCESS DENIED: No Write Down rule violated.")
        log_action(username, "WRITE", document, "DENIED")
        return False
