#randint is a good tool for random number generator for this

import random
from database import open_database
def generate_ticket_number(cursor):
    ticket_number = random.randint(1000000, 9999999)

    cursor.execute(
        "SELECT ticket_number FROM tickets WHERE ticket_number =?",
        (ticket_number,)
    )

    while cursor.fetchone() is not None:
        ticket_number = random.randint(1000000, 9999999)
        cursor.execute(
            "SELECT ticket_number FROM tickets WHERE ticket_number = ?",
            (ticket_number,)
        )
        return ticket_number

#saving process
    
def save_ticket(category_id, description, reporter_id, technician_id, priority, status):
    if not description.strip():
        raise ValueError("Please enter a ticket description.")
    if priority not in ["Low", "Medium", "High", "Urgent"]:
       raise ValueError("Invalid Ticket Priority.")
    if status not in ["Open", "In Progress", "Waiting", "Resolved"]:
        raise ValueError("Invalid Ticket Status.")

    connection = open_database

    try:
        cursor = connection.cursor()
        ticket_number = generate_ticket_number(cursor)
        cursor.execute("""
        INSERT INTO tickets (
            ticket_number,
            category_id,
            description,
            reporting_employee_id,
            assigned_technician_id,
            priority,
            status
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            ticket_number,
            category_id,
            description.strip(),
            reporter_id,
            technician_id,
            priority,
            status
        ))
        connection.commit()
        return ticket_number

    finally:
        connection.close()
        