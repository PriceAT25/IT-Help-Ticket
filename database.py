import sqlite3
DB_FILE = "helpdesk.db"


def open_database():
    db= sqlite3.connect(DB_FILE)
    db.execute("PRAGMA Foreign_keys = ON")
    return db
def setup_database():
    db = open_database()
    cursor = db.cursor()


#Need to make the employee tables plus
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
        employee_ID INTEGER PRIMARY KEY AUTOINCREMENT,
        employee_name TEXT NOT NULL,
        role TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS issue_categories (
    category_id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_name TEXT NOT NULL UNIQUE
    )
    """)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tickets (
    ticket_id INTEGER PRIMARY KEY AUTOINCREMENT,
    ticket_number INTEGER UNIQUE NOT NULL,
    category_id INTEGER NOT NULL,
    DESCRIPTION TEXT NOT NULL,
    reporting_employee_id INTEGER NOT NULL,
    assigned_technician_ID INTEGER,
    priority TEXT NOT NULL,
    status TEXT NOT NULL,
    FOREIGN KEY (category_id) REFERENCES issue_categories(category_id),
    FOREIGN KEY (reporting_employee_id) REFERENCES employees(employee_id),
    FOREIGN KEY (assigned_technician_ID) REferences employees (employee_id)
    )
    """)

    #create my ticket names

    categories = [
        "Monitor Replacement",
        "Screen Repair",
        "Mouse Issue",
        "Keyboard Issue",
        "Software Installation",
        "Network Issue",
        "Printer Issue",
        "Account Access",
        "General Issue"
    ]



    for category in categories:
        cursor.execute(
            "INSERT OR IGNORE INTO issue_categories (category_name) VALUES (?)",
            (category,)
        )

    db.commit()
    db.close()

