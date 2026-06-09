import sqlite3


def create_database():

    conn = sqlite3.connect("meetings.db")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS meetings(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transcript TEXT,
            summary TEXT,
            action_items TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_meeting(transcript, summary, action_items):

    conn = sqlite3.connect("meetings.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO meetings
        (transcript, summary, action_items)
        VALUES (?, ?, ?)
        """,
        (transcript, summary, action_items)
    )

    conn.commit()
    conn.close()


def get_meetings():

    conn = sqlite3.connect("meetings.db")

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM meetings")

    rows = cursor.fetchall()

    conn.close()

    return rows