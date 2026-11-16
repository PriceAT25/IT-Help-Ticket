from database import open_database

def add_default_employees():
    Employees = [
        ("Aidan Price", "Employee"),
        ("Raven Keyeski", "Employee"),
        ("Cameron Welter", "Employee"),
        ("Bruno Castelhano", "Employee"),
        ("Kellie Williams", "Employee"),
        ("Chad Bartz", "Employee"),
        ("Maddie Ursitz", "Employee"),
        ("Meg Burkett", "Employee"),
        ("Ryan Barthels", "Employee"),
        ("Josh Grugel", "Employee"),
        ("Riley Berends", "Technician"),
        ("Ryan Wendt", "Technician"),
        ("Brandon Thatcher", "Technician"),
        ("Lori Liddell", "Technician"),
        ("Denise Ives", "Technician"),
    ] 

    connection = open_database()
    cursor = connection.cursor()

    for name, role in Employees:
        cursor.execute("""
            SELECT employee_id FROM Employees
            WHERE employee_name = ? AND role = ?
        """, (name, role))

        existing_employee = cursor.fetchone()

        if existing_employee is None:
            cursor.execute("""
                INSERT INTO Employees (employee_name, role)
                VALUES (?, ?)
            """, (name, role))

    connection.commit()
    connection.close()


def get_employees():
    connection = open_database()
    cursor = connection.cursor()

    cursor.execute("""
            SELECT employee_id, employee_name
            FROM Employees
            WHERE role = 'Employee'
        """)

    employee_list = cursor.fetchall()
    connection.close()

    return employee_list

def get_technicians():
    connection = open_database()
    cursor = connection.cursor()

    cursor.execute("""
    SELECT employee_id, employee_name
    FROM Employees
    WHERE role = 'Technician'
    """)

    technician_list = cursor.fetchall()
    connection.close()
    return technician_list
