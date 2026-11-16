#build the window for creating new tickets
#For now following items should be there
#Issue Category, Description, Employee who reported issue, Technician to assign, Priority, and status 

import tkinter
from database import open_database
from employees import get_employees, get_technicians
from tickets import save_ticket, get_all_tickets
from tkinter import ttk, messagebox

def open_ticket_form(parent):
    ticket_window = tkinter.Toplevel(parent)
    ticket_window.title("Create New Ticket")
    ticket_window.geometry("550x700")
    ticket_window.configure(bg="#F4F6F9")
    ticket_window.resizable(False, False)

    title = tkinter.Label(
        ticket_window,
        text="Create New Ticket",
        font=("Arial", 20, "bold"),
        bg="#F4F6F9",
        fg="#1F2937"
    )

    title.pack(pady=20)


    category_label = tkinter.Label(
        ticket_window,
        text="Issue Category",
        font=("Arial", 11, "bold"),
        bg="#F4F6F9",
        fg="#1F2937"
    )
    category_label.pack(anchor="w", padx=40, pady=(10, 5))

    connection = open_database()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT category_id, category_name 
        FROM issue_categories
        """)

    categories = cursor.fetchall()
    connection.close()

    category_list = [category[1] for category in categories]
    category_ids = {category[1]: category[0] for category in categories}
    category_dropdown = ttk.Combobox(
        ticket_window,
        values=category_list,
        state= "readonly",
        font=("Arial", 11)
    )
    category_dropdown.pack(fill="x", padx=40, ipady=5)

    description_label = tkinter.Label(
        ticket_window,
        text="Description",
        font=("Arial", 11, "bold"),
        bg="#F4F6F9",
        fg="#1F2937"
    )

    description_label.pack(anchor="w", padx=40, pady=(20, 5))
    description_box = tkinter.Text(
        ticket_window,
        height=5,
        font=("Arial", 11),
        wrap="word",
        relief="solid",
        borderwidth=1
    )
    description_box.pack(fill="x", padx=40)

#employee dropdown

    employee_label = tkinter.Label(
        ticket_window,
        text="Reporting Employee",
        font=("Arial", 11, "bold"),
        bg="#F4F6F9",
        fg="#1F2937"
    )

    employee_label.pack(anchor="w", padx=40, pady=(20,5))
    employees = get_employees()
    employee_list = [employee[1] for employee in employees]
    employee_ids = {employee[1]: employee[0] for employee in employees}

    employee_dropdown = ttk.Combobox(
        ticket_window,
        values=employee_list,
        state="readonly",
        font=("Arial", 11)
    )

    employee_dropdown.pack(fill="x", padx=40, ipady=5)

#technician dropdown

    technician_label = tkinter.Label(
        ticket_window,
        text="Assigned Technician",
        font=("Arial", 11, "bold"),
        bg="#F4F6F9",
        fg="#1F2937"
    )

    technician_label.pack(anchor="w", padx=40, pady=(20, 5))
    technicians = get_technicians()
    technician_list= ["Unassigned"] +[
        technician[1] for technician in technicians
    ]
    technician_ids = {technician[1]: technician[0] for technician in technicians}

    technician_dropdown = ttk.Combobox(
    ticket_window,
    values=technician_list,
    state="readonly",
    font=("Arial", 11)
)
    technician_dropdown.pack(fill="x", padx=40, ipady=5)
    technician_dropdown.set("Unassigned")

    #ticket priority code

    priority_label = tkinter.Label(
        ticket_window,
        text="Priority",
        font=("Arial", 11, "bold"),
        bg="#F4F6F9",
        fg="#1F2937"
    )

    priority_label.pack(anchor="w", padx=40, pady=(20, 5))
    priority_dropdown = ttk.Combobox(
        ticket_window,
        values=["Low", "Medium", "High", "Urgent"],
        state="readonly",
        font=("Arial", 11)
    )

    priority_dropdown.pack(fill="x", padx=40, ipady=5)
    priority_dropdown.set("Medium")

    #Ticket Status 
    status_label = tkinter.Label(
        ticket_window,
        text="Status",
        font=("Arial", 11, "bold"),
        bg="#F4F6F9",
        fg="#1F2937"
    )

    status_label.pack(anchor="w", padx=40, pady=(20, 5))
    status_dropdown = ttk.Combobox(
        ticket_window,
        values=["Open", "In Progress", "Waiting", "Resolved"],
        state="readonly",
        font=("Arial", 11)
    )

    status_dropdown.pack(fill="x", padx=40, ipady=5)
    status_dropdown.set("Open")

    #Save the tickets

    def save_new_ticket():
        category = category_dropdown.get()
        description = description_box.get("1.0", "end").strip()
        employee = employee_dropdown.get()
        technician = technician_dropdown.get()
        priority = priority_dropdown.get()
        status = status_dropdown.get()

        if not category:
            messagebox.showerror(
                "Missing Information",
                "Please select an issue category."
            )
            return
        if not employee:
            messagebox.showerror(
                "Missing Information",
                "Please Select a reporting employee."
            )
            return
        if not technician:
            technician = "Unassigned"

        category_id = category_ids[category]
        reporter_id = employee_ids[employee]

        if technician == "Unassigned":
            technician_id = None
        else:
            technician_id = technician_ids[technician]

        try:
            ticket_number = save_ticket(
                category_id,
                description,
                reporter_id,
                technician_id,
                priority,
                status
            )

            messagebox.showinfo(
                "Ticket Saved",
                f"Ticket #{ticket_number} was created successfully!"
            )
            ticket_window.destroy()

        except ValueError as error:
            messagebox.showerror("Invalid Ticket", str(error))

    save_button = tkinter.Button(
            ticket_window,
            text="Save Ticket",
            font=("Arial", 11, "bold"),
            bg="#2563EB",
            fg="white",
            relief="flat",
            borderwidth=0,
            padx=20,
            pady=10,
            command=save_new_ticket
    )
    save_button.pack(pady=20)

def open_all_tickets(parent):
    tickets_window = tkinter.Toplevel(parent)
    tickets_window.title("All Tickets")
    tickets_window.geometry("1200x700")
    tickets_window.configure(bg="#F4F6F9")

    title = tkinter.Label(
        tickets_window,
        text="All Tickets",
        font=("Arial", 20, "bold"),
        bg="#F4F6F9",
        fg="#1F2937"
    )
    title.pack(pady=20)

    columns = (
        "Ticket Number",
        "Category",
        "Description",
        "Reporting Employee",
        "Assigned Technician",
        "Priority",
        "Status"
    )

    ticket_table = ttk.Treeview(
        tickets_window,
        columns=columns,
        show="headings"
    )

    ticket_table.heading("Ticket Number", text="Ticket #")
    ticket_table.heading("Category", text="Category")
    ticket_table.heading("Description", text="Description")
    ticket_table.heading("Reporting Employee", text="Reported By")
    ticket_table.heading("Assigned Technician", text="Assigned To")
    ticket_table.heading("Priority", text="Priority")
    ticket_table.heading("Status", text="Status")

    #formating come back if it looks weird

    ticket_table.column("Ticket Number", width=100, anchor="center")
    ticket_table.column("Category", width=150)
    ticket_table.column("Description", width=250)
    ticket_table.column("Reporting Employee", width=160)
    ticket_table.column("Assigned Technician", width=160)
    ticket_table.column("Priority", width=100, anchor="center")
    ticket_table.column("Status", width=120, anchor="center")

    ticket_table.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=20
    )

    tickets = get_all_tickets()
    for ticket in tickets:
        ticket_table.insert(
            "",
            "end",
            values=ticket
        )