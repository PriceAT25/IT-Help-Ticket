import tkinter
from  interface import open_ticket_form, open_all_tickets, open_kanban_board
from tkinter import ttk
from database import setup_database, open_database
from employees import add_default_employees





#design of windows itself. Come back here if need to change color or formating


class HelpDeskApp:
    def __init__(self, window):
        self.window =window
        self.window.title("IT Help Desk")
        self.window.geometry("1200x750")
        self.window.configure(bg="#F4F6F9")
        self.window.resizable(True, True)

        self.create_layout()
        

    def create_layout(self):
        self.navigation_bar = tkinter.Frame(
            self.window,
            bg="white",
            height=70
        )
        self.navigation_bar.pack(fill="x")
        self.navigation_bar.pack_propagate(False)

        app_title = tkinter.Label(
            self.navigation_bar,
            text="IT Desk" , 
            font=("Arial", 20, "bold"),
            bg="white",
            fg="#1F2937"
        )
        app_title.pack(side="left", padx=25)

        self.navigation_buttons = tkinter.Frame(
            self.navigation_bar,
            bg="white"
        )
        self.navigation_buttons.pack(side="right", padx=20)

        self.dashboard_button = tkinter.Button(
            self.navigation_buttons,
            text="Dashboard",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#2563EB",
            relief="flat",
            borderwidth=0,
            padx = 12,
            pady = 10
        )

        self.dashboard_button.pack(side = "left")

        self.kanbana_button = tkinter.Button(
            self.navigation_buttons,
            text= "Kanban Board",
            font=("Arial", 11),
            bg="white",
            fg="#4B5563",
            relief = "flat",
            borderwidth=0,
            padx = 12,
            pady = 10,
            command=lambda: open_kanban_board(self.window)
        )

        self.kanbana_button.pack(side="left")

        self.tickets_button = tkinter.Button(
            self.navigation_buttons,
            text="All Tickets",
            font=("Arial", 11),
            bg="white",
            fg="#4b5563",
            relief="flat",
            borderwidth=0,
            padx = 12,
            pady = 10,
            command=lambda: open_all_tickets(self.window)
        )
        self.tickets_button.pack(side="left")



        self.technicians_button =tkinter.Button(
            self.navigation_buttons,
            text="Technicians",
            font=("Arial", 11),
            bg = "white",
            fg= "#4B5563",
            relief="flat",
            borderwidth=0,
            padx = 12,
            pady = 10
        )
        self.technicians_button.pack(side="left")

        self.new_ticket_button = tkinter.Button(
            self.navigation_buttons,
            text=" + New Ticket",
            font=("Arial", 11, "bold"),
            bg="#2563EB",
            fg="white",
            relief="flat",
            borderwidth=0,
            padx=15,
            pady=10,
            command=lambda: open_ticket_form(self.window)
        )
        self.new_ticket_button.pack(side="left", padx=10)
#come back and look at coloring again. Not in love with this  maybe UWW themed???



setup_database()
add_default_employees()
window = tkinter.Tk()
application = HelpDeskApp(window)

window.mainloop()

#general notes spot:
#Font could be better - Can't think of the wording but something more "Professional"
#might remove the technicians part. will decide later. for now leaving it in here
#like the idea of UWW themed coloring from earlier