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

    connection = open_database()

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

#Save the tickets on main screen

def get_all_tickets(search_text=""):
    connection = open_database()
    cursor = connection.cursor()

    cursor.execute("""
    Select
        tickets.ticket_number,
        issue_categories.category_name,
        tickets.description,
        reporter.employee_name,
        technician.employee_name,
        tickets.priority,
        tickets.status
    FROM tickets
    JOIN issue_categories
        ON tickets.category_id = issue_categories.category_id
    JOIN employees AS reporter
        ON tickets.reporting_employee_id = reporter.employee_id
    LEFT JOIN employees AS technician
        ON tickets.assigned_technician_id = technician.employee_id
    WHERE
        CAST(tickets.ticket_number AS TEXT) LIKE :search_term
        OR issue_categories.category_name LIKE :search_term
        OR tickets.description LIKE :search_term
        OR reporter.employee_name LIKE :search_term
        OR technician.employee_name LIKE :search_term
    ORDER BY tickets.ticket_id DESC
""", {
    "search_term": f"%{search_text}%"
})

    tickets = cursor.fetchall()
    connection.close()

    return tickets

def get_tickets_by_status(status):
    connection = open_database()
    cursor = connection.cursor()

    cursor.execute("""
        Select
            tickets.ticket_number,
            issue_categories.category_name,
            tickets.description,
            tickets.priority
        FROM tickets
        JOIN issue_categories
            ON tickets.category_id = issue_categories.category_id
        WHERE tickets.status = :status
        ORDER BY ticket_id DESC
    """, {
        "status": status
    })

    tickets = cursor.fetchall()
    connection.close()
    return tickets

def get_ticket_counts():
    connection = open_database()
    cursor = connection.cursor()
    cursor.execute("""
        SELECT
            COUNT(*),
            SUM(CASE WHEN status = 'Open' THEN 1 ELSE 0 END),
            SUM(CASE WHEN status = 'In Progress' THEN 1 ELSE 0 END),
            SUM(CASE WHEN status = 'Waiting' THEN 1 ELSE 0 END),
            SUM(CASE WHEN status = 'Resolved' THEN 1 ELSE 0 END)
        FROM tickets
    """)

    counts = cursor.fetchone()
    connection.close()
    return counts

def get_recent_tickets():
    connection = open_database()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            tickets.ticket_number,
            issue_categories.category_name,
            technician.employee_name,
            tickets.priority,
            tickets.status
        FROM tickets
        JOIN issue_categories
            ON tickets.category_id = issue_categories.category_id
        LEFT JOIN employees AS technician
            ON tickets.assigned_technician_id = technician.employee_id
        ORDER BY tickets.ticket_id DESC
        LIMIT 5
        """)
    tickets = cursor.fetchall()
    connection.close()

    return tickets


def get_ticket_priority_counts():
    connection = open_database()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            SUM(CASE WHEN priority = 'Urgent' THEN 1 ELSE 0 END),
            SUM(CASE WHEN priority = 'High' THEN 1 ELSE 0 END),
            SUM(CASE WHEN priority = 'Medium' THEN 1 ELSE 0 END),
            SUM(CASE WHEN priority = 'Low' THEN 1 ELSE 0 END)
        FROM tickets
    """)

    counts = cursor.fetchone()
    connection.close()
    return counts


def get_ticket_by_number(ticket_number):
        connection= open_database()
        cursor = connection.cursor()

        cursor.execute("""
        SELECT
            tickets.ticket_number,
            issue_categories.category_name,
            tickets.description,
            reporter.employee_name,
            COALESCE(technician.employee_name, 'Unassigned'),
            tickets.priority,
            tickets.status
        FROM tickets
        JOIN issue_categories
            ON tickets.category_id = issue_categories.category_id
        JOIN employees AS reporter
            ON tickets.reporting_employee_id = reporter.employee_id
        LEFT JOIN employees AS technician
            ON tickets.assigned_technician_id = technician.employee_id
        WHERE tickets.ticket_number = ?
    """, (ticket_number,))

        ticket = cursor.fetchone()
        connection.close()

        return ticket

def update_ticket(ticket_number, technician_id, priority, status):
    if priority not in ["Low", "Medium", "High", "Urgent"]:
        raise ValueError("Invalid Ticket Priority.")
    if status not in ["Open", "In Progress", "Waiting", "Resolved"]:
        raise ValueError("Invalid Ticket Status.")

    connection = open_database()
    
    try:
        cursor = connection.cursor()
        cursor.execute("""
            UPDATE tickets
            SET assigned_technician_id = ?,
                priority = ?,
                status = ?
            WHERE ticket_number = ?
        """, (technician_id, priority, status, ticket_number))

        connection.commit()
    finally:
        connection.close()