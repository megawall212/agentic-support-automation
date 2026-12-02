import sqlite3


# find the tickets by category
def search_tickets(category:str):
    """Help me find support tickets by category such as WiFi, Canvas or GatorLink."""

    print(f"[Tool] Searching tickets for {category}")

    
    conn = sqlite3.connect("gator_support.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT ticket_id, issue, status
        FROM tickets
        WHERE category = ?
    """, (category,))

    # retreving the remaining matching records
    results = cursor.fetchall()

    conn.close()

    return results


# get student tickets using join in sql
def get_student_tickets(first_name:str):
    """Now help me find support tickets submitted by a student's first name."""

    print(f"[Tool] Finding tickets for {first_name}")

    conn = sqlite3.connect("gator_support.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT students.first_name, tickets.issue, tickets.status
        FROM students
        JOIN tickets
        ON students.student_id = tickets.student_id
        WHERE students.first_name = ?
    """, (first_name,))

    results = cursor.fetchall()

    conn.close()

    return results


# linear search for tickets containing a keyword
def search_by_keyword(keyword:str):
    """Next, find tickets containing a keyword in the issue description."""

    
    print(f"[Tool] Searching for keyword: {keyword}")

    conn = sqlite3.connect("gator_support.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT ticket_id, issue, status
        FROM tickets
    """)

    tickets = cursor.fetchall()
    conn.close()

    results = []

    # Go through each ticket
    for ticket in tickets:
        issue = ticket[1]

        if keyword.lower() in issue.lower():
            results.append(ticket)

    return results

# Count by catogories

def count_tickets():
    """OK finally help us count the number of support tickets in each category."""

    print("[Tool] Counting tickets by category")

    
    conn = sqlite3.connect("gator_support.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category, COUNT(*)
        FROM tickets
        GROUP BY category
        ORDER BY COUNT(*) DESC
    """)

    results = cursor.fetchall()

    conn.close()

    return results



#testing
if __name__ == "__main__":
    print(count_tickets())
    