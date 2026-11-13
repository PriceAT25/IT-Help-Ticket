#build the window for creating new tickets
#For now following items should be there
#Issue Category, Description, Employee who reported issue, Technician to assign, Priority, and status 

import tkinter
from tkinter import ttk
from database import open_database

def open_ticket_form(parent):
    ticket_window = tkinter.Toplevel(parent)
    ticket_window.title("Create New Ticket")
    ticket_window.geometry("550x600")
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
        SELECT category_name
        FROM issue_categories
        """)

    categories = cursor.fetchall()
    connection.close()

    category_list = [category[0] for category in categories]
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