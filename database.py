import sqlite3

from config import DATABASE_PATH


def get_connection():

    return sqlite3.connect(
        DATABASE_PATH,
        check_same_thread=False
    )


def initialize_database():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""

        CREATE TABLE IF NOT EXISTS notes (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            title TEXT,

            original_filename TEXT,

            content TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

        )

    """)

    connection.commit()

    connection.close()


def save_note(title, filename, content):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""

        INSERT INTO notes
        (title, original_filename, content)

        VALUES (?, ?, ?)

    """, (title, filename, content))

    connection.commit()

    connection.close()


def get_all_notes():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""

        SELECT id, title, original_filename,
        content, created_at

        FROM notes

        ORDER BY id DESC

    """)

    notes = cursor.fetchall()

    connection.close()

    return notes


def delete_note(note_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""

        DELETE FROM notes WHERE id = ?

    """, (note_id,))

    connection.commit()

    connection.close()