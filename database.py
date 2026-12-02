import sqlite3


def setup_database():
    conn = sqlite3.connect("gator_support.db")
    cursor = conn.cursor()

    # uf student table
    # cursor is for sql command
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY,
            first_name TEXT,
            last_name TEXT
        )
    """)

    # next we have support ticket table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            ticket_id INTEGER PRIMARY KEY,
            student_id INTEGER,
            category TEXT,
            issue TEXT,
            status TEXT,
            FOREIGN KEY (student_id)
                REFERENCES students(student_id)
        )
    """)

    # some student data examples
    students = [
        (1, "Alex", "Smith"),
        (2, "Johnson", "Li"),
        (3, "Daniel", "Cheung"),
        (4, "Sarah", "Brown")
    ]

    for student in students:
        cursor.execute(""" INSERT OR IGNORE INTO students VALUES (?, ?, ?) """, student)

    # some IT support tickets
    # ticket_id, student_id, category, issue,status
    tickets = [
        (1, 1, "WiFi", "Cannot connect to eduroam", "Open"),
        (2, 2, "Canvas", "Cannot access DSA materials", "Open"),
        (3, 3, "WiFi", "Internet disconnects at Marston", "Closed"),
        (4, 4, "GatorLink", "Forgot my password", "Closed"),
        (5, 1, "WiFi", "Slow internet at Library West", "Open"),
        (6, 2, "Canvas", "Assignment upload failed", "Open")
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO tickets
        VALUES (?, ?, ?, ?, ?)
    """, tickets)

    # save changes and close connection
    conn.commit()
    conn.close()


if __name__ == "__main__":
    setup_database()
    print("ADT & Gator support database is ready!")