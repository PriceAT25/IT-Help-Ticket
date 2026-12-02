#build the window for creating new tickets
#For now following items should be there
#Issue Category, Description, Employee who reported issue, Technician to assign, Priority, and status 

import tkinter
from database import open_database
from employees import get_employees, get_technicians
from tickets import save_ticket, get_all_tickets, get_tickets_by_status, get_ticket_by_number, update_ticket
from tkinter import ttk, messagebox

def open_ticket_form(parent, refresh_dashboard=None):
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
            if refresh_dashboard:
                refresh_dashboard()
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

def open_ticket_details(parent, ticket_number, refresh_dashboard=None, refresh_kanban=None, refresh_all_tickets=None):
    ticket = get_ticket_by_number(ticket_number)
    if ticket is None:
        messagebox.showerror(
            "Ticket Not Found.",
            "Could Not Find This Ticket."
        )
        return
    details_window = tkinter.Toplevel(parent)
    details_window.title(f"Ticket #{ticket[0]}")
    details_window.geometry("550x550")
    details_window.configure(bg="#F4F6F9")
    details_window.resizable(False, False)

    title = tkinter.Label(
        details_window,
        text=f"Ticket #{ticket[0]}",
        font=("Arial", 20, "bold"),
        bg="#F4F6F9",
        fg="#1F2937"
    )
    title.pack(pady=20)
    ticket_fields = [
        ("Issue Category", ticket[1]),
        ("Description", ticket[2]),
        ("Reporting Employee", ticket[3]),
    ]
    for field_name, field_value in ticket_fields:
        field_label = tkinter.Label(
            details_window,
            text=field_name,
            font=("Arial", 10, "bold"),
            bg = "#F4F6F9",
            fg="#4B5563"
        )
        field_label.pack(anchor="w", padx=40, pady=(10, 2))

        value_label = tkinter.Label(
            details_window,
            text=field_value,
            font=("Arial", 11),
            bg="white",
            fg="#1F2937",
            wraplength=450,
            justify="left",
            padx=10,
            pady=8
        )
        value_label.pack(fill="x", padx=40)
    technician_label = tkinter.Label(
            details_window,
            text="Assigned Technician",
            font=("Arial", 10, "bold"),
            bg="#F4F6F9",
            fg="#4B5563"
    )

    technician_label.pack(anchor="w", padx=40, pady=(10, 2))

    technicians = get_technicians()
    technician_list = ["Unassigned"] + [
        technician[1] for technician in technicians
    ]

    technician_ids = {
        technician[1]: technician[0] for technician in technicians
    }

    technician_dropdown = ttk.Combobox(
        details_window,
        values=technician_list,
        state= "readonly",
        font=("Arial", 11)
    )
    technician_dropdown.pack(fill="x", padx=40, ipady=5)
    technician_dropdown.set(ticket[4])

    priority_label = tkinter.Label(
        details_window,
        text="Priority",
        font=("Arial", 10, "bold"),
        bg="#F4F6F9",
        fg="#4B5563"
    )

    priority_label.pack(anchor="w", padx=40,pady=(10,2))

    priority_dropdown = ttk.Combobox(
        details_window,
        values=["Low", "Medium", "High", "Urgent"],
        state="readonly",
        font=("Arial", 11)
    )
    priority_dropdown.pack(fill="x", padx=40, ipady=5)

    priority_dropdown.set(ticket[5])

    status_label = tkinter.Label(
        details_window,
        text="Status", 
        font=("Arial", 10, "bold"),
        bg="#F4F6F9",
        fg="#4B5563"
    )
    status_label.pack(anchor="w", padx=40, pady=(10,2))

    status_dropdown = ttk.Combobox(
        details_window,
        values=["Open", "In Progress", "Waiting", "Resolved"],
        state="readonly",
        font=("Arial", 11)
    )
    status_dropdown.pack(fill="x", padx=40, ipady=5)
    status_dropdown.set(ticket[6])

    def save_changes():
        technician = technician_dropdown.get()
        if technician=="Unassigned":
            technician_id = None
        else:
            technician_id = technician_ids[technician]

        try:
            update_ticket(
                ticket_number,
                technician_id,
                priority_dropdown.get(),
                status_dropdown.get()
            )
        except ValueError as error:
            messagebox.showerror("Invalid Ticket", str(error))

        else:
            messagebox.showinfo(
                "Changes Have Been Saved",
                "Ticket Updated Successfully"
            )
            if refresh_dashboard:
                refresh_dashboard()
            if refresh_kanban:
                refresh_kanban()
            if refresh_all_tickets:
                refresh_all_tickets()
            details_window.destroy()

    save_button = tkinter.Button(
        details_window,
        text="Save Changes",
        font=("Arial", 11, "bold"),
        bg="#2563EB", 
        fg="white",
        relief="flat",
        padx=20,
        pady=10,
        command=save_changes
    )
    save_button.pack(pady=20)



def open_all_tickets(parent, refresh_dashboard=None):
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

    
    search_entry = tkinter.Entry(
        tickets_window,
        width=40,
        font=("Arial", 12)
    )
    search_entry.pack(padx=25, pady=10, anchor="w")

    def load_tickets():
        for row in ticket_table.get_children():
            ticket_table.delete(row)
        search_text = search_entry.get()
        tickets = get_all_tickets(search_text)
        for ticket in tickets:
            ticket_table.insert("", "end", values=ticket)

    def open_selected_ticket(event):
        selected_item = ticket_table.selection()

        if selected_item:
            ticket = ticket_table.item(selected_item[0], "values")
            ticket_number = ticket[0]

            open_ticket_details(
                tickets_window,
                ticket_number,
                refresh_dashboard,
                refresh_all_tickets=load_tickets
            )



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

    search_entry.bind("<Return>", lambda event: load_tickets())
    ticket_table.bind("<Double-1>", open_selected_ticket)
    load_tickets()

#come back for board size/color
def open_kanban_board(parent, refresh_dashboard=None):
    kanban_window = tkinter.Toplevel(parent)
    kanban_window.title("Kanban Board")
    kanban_window.geometry("1200x700")
    kanban_window.configure(bg="#F4F6F9")

    title = tkinter.Label(
        kanban_window,
        text="Kanban Board",
        font=("Arial", 20, "bold"),
        bg="#F4F6F9",
        fg="#1F2937"
    )
    title.pack(pady=20)

    board_frame = tkinter.Frame(
        kanban_window,
        bg="#F4F6F9"

    )
    board_frame.pack(fill="both", expand=True, padx=20, pady=10)
    def refresh_kanban_board():
        for widget in board_frame.winfo_children():
            widget.destroy()
        open_column = tkinter.Frame(
            board_frame,
            bg="white",
            relief="solid",
            borderwidth=1
        )
        open_column.pack(side="left", fill="both", expand=True, padx=5)

        open_label = tkinter.Label(
            open_column,
            text="Open",
            font=("Arial", 13, "bold"),
            bg="white",
            fg="#1F2937"
        )
        open_label.pack(pady=15)

        open_tickets = get_tickets_by_status("Open")
        for ticket in open_tickets:
            ticket_label = tkinter.Label(
                open_column,
                text=f"#{ticket[0]} - {ticket[1]}\n{ticket[2]}\nPriority: {ticket[3]}",
                font=("Arial", 10),
                bg="white",
                fg="#1F2937",
                wraplength=230,
                justify="left",
                cursor="hand2"
            )
            ticket_label.bind(
                "<Button-1>",
                lambda event, number=ticket[0]: open_ticket_details(
                    kanban_window, number, refresh_dashboard, refresh_kanban_board
                )
            )
            ticket_label.pack(fill="x", padx=10, pady=5)


        progress_column = tkinter.Frame(
            board_frame,
            bg="white",
            relief="solid",
            borderwidth=1
        )
        progress_column.pack(side="left", fill="both", expand=True, padx=5)
        progress_label = tkinter.Label(
            progress_column,
            text="In Progress",
            font=("Arial", 13, "bold"),
            bg="white",
            fg="#1F2937"
        )
        progress_label.pack(pady=15)

        progress_tickets = get_tickets_by_status("In Progress")
        for ticket in progress_tickets:
            ticket_label = tkinter.Label(
                progress_column,
                text=f"#{ticket[0]} - {ticket[1]}\n{ticket[2]}\nPriority: {ticket[3]}",
                font=("Arial", 10),
                bg="white",
                fg="#1F2937",
                wraplength=230,
                justify="left",
                cursor="hand2"
            )
            ticket_label.bind(
                        "<Button-1>",
                        lambda event, number=ticket[0]: open_ticket_details(
                            kanban_window, number, refresh_dashboard, refresh_kanban_board
                        )
                    )
            ticket_label.pack(fill="x", padx=10, pady=5)
            

        waiting_column = tkinter.Frame(
            board_frame,
            bg="white",
            relief="solid",
            borderwidth=1
        )
        waiting_column.pack(side="left", fill="both", expand=True, padx=5)
        waiting_label = tkinter.Label(
            waiting_column,
            text="Waiting",
            font=("Arial", 13, "bold"),
            bg="white",
            fg="#1F2937"
        )
        waiting_label.pack(pady=15)

        waiting_tickets = get_tickets_by_status("Waiting")

        for ticket in waiting_tickets:
            ticket_label = tkinter.Label(
                waiting_column,
                text=f"#{ticket[0]} - {ticket[1]}\n{ticket[2]}\nPriority: {ticket[3]}",
                font=("Arial", 10),
                bg="white",
                fg="#1F2937",
                wraplength=230,
                justify="left",
                cursor="hand2"
            )
            ticket_label.bind(
                        "<Button-1>",
                        lambda event, number=ticket[0]: open_ticket_details(
                            kanban_window, number, refresh_dashboard, refresh_kanban_board
                        )
                    )
            ticket_label.pack(fill="x", padx=10, pady=5)
            

        resolved_column = tkinter.Frame(
            board_frame,
            bg="white",
            relief="solid",
            borderwidth=1
        )
        resolved_column.pack(side="left", fill="both", expand=True, padx=5)

        resolved_label = tkinter.Label(
            resolved_column,
            text="Resolved",
            font=("Arial", 13, "bold"),
            bg="white",
            fg="#1F2937"
        )
        resolved_label.pack(pady=15)

        resolved_tickets = get_tickets_by_status("Resolved")

        for ticket in resolved_tickets:
            ticket_label = tkinter.Label(
                resolved_column,
                text=f"#{ticket[0]} - {ticket[1]}\n{ticket[2]}\nPriority: {ticket[3]}",
                font=("Arial", 10),
                bg="white",
                fg="#1F2937",
                wraplength=230,
                justify="left",
                cursor="hand2"
            )
            ticket_label.bind(
                        "<Button-1>",
                        lambda event, number=ticket[0]: open_ticket_details(
                            kanban_window, number, refresh_dashboard, refresh_kanban_board
                        )
                    )
            ticket_label.pack(fill="x", padx=10, pady=5)
    refresh_kanban_board()