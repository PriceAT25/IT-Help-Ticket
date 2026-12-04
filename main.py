import tkinter
from  interface import open_ticket_form, open_all_tickets, open_kanban_board
from tkinter import ttk
from database import setup_database, open_database
from tickets import get_ticket_counts, get_recent_tickets, get_ticket_priority_counts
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
        self.load_dashboard_count()
        

    def create_layout(self):
        self.navigation_bar = tkinter.Frame(
            self.window,
            bg="white",
            height=70
        )
        self.navigation_bar.pack(fill="x")
        self.navigation_bar.pack_propagate(False)

        self.dashboard_frame = tkinter.Frame(
            self.window,
            bg="#F4F6F9"
        )
        self.dashboard_frame.pack(fill="both", expand=True)

        self.dashboard_title = tkinter.Label(
            self.dashboard_frame,
            text="Dashboard",
            font=("Arial", 22, "bold"),
            bg="#F4F6F9",
            fg="#1F2937"
        )
        self.dashboard_title.pack(anchor="w", padx=30, pady=25)
        self.status_frame = tkinter.Frame(
            self.dashboard_frame,
            bg="#F4F6F9"
        )
        self.status_frame.pack(fill="x", padx=30, pady=10)

        self.total_tickets_card = tkinter.Frame(
            self.status_frame,
            bg="white",
            relief="solid",
            borderwidth=1,
            padx=20,
            pady=20
        )
        self.total_tickets_card.pack(side="left", fill="both", expand=True, padx=5)

        self.total_tickets_label = tkinter.Label(
            self.total_tickets_card,
            text="Total Tickets",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#4B5563"
        )
        self.total_tickets_label.pack(anchor="w")

        self.total_tickets_value = tkinter.Label(
            self.total_tickets_card,
            text="0",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#1F2937"
        )

        self.total_tickets_value.pack(anchor="w", pady=(10,0))

        self.open_tickets_card = tkinter.Frame(
            self.status_frame,
            bg="white",
            relief="solid",
            borderwidth=1,
            padx=20,
            pady=20
        )
        self.open_tickets_card.pack(side="left", fill="both", expand=True, padx=5)

        self.open_tickets_label = tkinter.Label(
            self.open_tickets_card,
            text="Open Tickets",
            font=("Arial", 11, "bold"), 
            bg="white",
            fg="#4B5563"
        )
        self.open_tickets_label.pack(anchor="w")

        self.open_tickets_value = tkinter.Label(
            self.open_tickets_card,
            text="0",
            font=("Arial", 24, "bold"),
            bg="white",
            fg= "#1F2937"
        )
        self.open_tickets_value.pack(anchor="w", pady=(10,0))

        self.progress_tickets_card = tkinter.Frame(
            self.status_frame,
            bg="white",
            relief="solid",
            borderwidth=1,
            padx=20,
            pady=20
        )
        self.progress_tickets_card.pack(side="left", fill="both", expand=True, padx=5)

        self.progress_tickets_label = tkinter.Label(
            self.progress_tickets_card,
            text="In Progress",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#4B5563"
        )
        self.progress_tickets_label.pack(anchor="w")

        self.progress_tickets_value = tkinter.Label(
            self.progress_tickets_card,
            text="0",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#1F2937"
        )
        self.progress_tickets_value.pack(anchor="w", pady=(10, 0))


        self.waiting_tickets_card=tkinter.Frame(
            self.status_frame,
            bg="white",
            relief="solid",
            borderwidth=1,
            padx=20,
            pady=20
        )
        self.waiting_tickets_card.pack(side="left", fill="both", expand=True, padx=5)

        self.waiting_tickets_label = tkinter.Label(
            self.waiting_tickets_card,
            text="Waiting",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#4B5563"
        )
        self.waiting_tickets_label.pack(anchor="w")

        self.waiting_tickets_value = tkinter.Label(
            self.waiting_tickets_card,
            text="0",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#1F2937"
            )
        self.waiting_tickets_value.pack(anchor="w", pady=(10,0))

        self.resolved_tickets_card = tkinter.Frame(
            self.status_frame,
            bg="white",
            relief="solid",
            borderwidth=1,
            padx=20,
            pady=20
        )
        self.resolved_tickets_card.pack(side="left", fill="both", expand=True, padx=5)

        self.resolved_tickets_label = tkinter.Label(
            self.resolved_tickets_card,
            text="Resolved",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#4B5563"
        )
        self.resolved_tickets_label.pack(anchor="w")

        self.resolved_tickets_value=tkinter.Label(
            self.resolved_tickets_card,
            text="0",
            font=("Arial", 24, "bold"),
            bg="white",
            fg="#1F2937"
        )
        self.resolved_tickets_value.pack(anchor="w", pady=(10,0))

        self.lower_dashboard_frame = tkinter.Frame(
            self.dashboard_frame,
            bg="#F4F6F9"
        )
        self.lower_dashboard_frame.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=15
        )
        self.recent_tickets_frame = tkinter.Frame(
            self.lower_dashboard_frame,
            bg="white",
            relief="solid",
            borderwidth=1
        )
        self.recent_tickets_frame.pack(
            side="left", 
            fill="both",
            expand=True,
            padx=5
        )
        self.priority_frame = tkinter.Frame(
            self.lower_dashboard_frame,
            bg="white",
            relief="solid",
            borderwidth=1
        )
        self.priority_frame.pack(
            side="left",
            fill="both",
            expand=True,
            padx=5
        )

        recent_title = tkinter.Label(
            self.recent_tickets_frame,
            text="Recent Tickets",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#1F2937"
        )
        recent_title.pack(anchor="w", padx=20, pady=15)

        recent_columns = (
            "Ticket",
            "Issue",
            "Technician",
            "Priority",
            "Status"
        )

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Recent.Treeview",
            font = ("Arial", 14),
            rowheight=42,
            background="white",
            foreground="#1F2937"
        )

        style.configure(
            "Recent.Treeview.Heading",
            font=("Arial", 13, "bold")
        )

        self.recent_tickets_table = ttk.Treeview(
            self.recent_tickets_frame,
            columns=recent_columns,
            show="headings",
            height=5,
            style="Recent.Treeview"
        )

        self.recent_tickets_table.heading("Ticket", text="Ticket #")
        self.recent_tickets_table.heading("Issue", text="Issue")
        self.recent_tickets_table.heading("Technician", text="Technician")
        self.recent_tickets_table.heading("Priority", text="Priority")
        self.recent_tickets_table.heading("Status", text="Status")

        self.recent_tickets_table.column("Ticket", width=85, anchor="center")
        self.recent_tickets_table.column("Issue", width=115)
        self.recent_tickets_table.column("Technician", width=110)
        self.recent_tickets_table.column("Priority", width=75, anchor="center")
        self.recent_tickets_table.column("Status", width=90, anchor="center")

        self.recent_tickets_table.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(0, 15)
        )

        priority_title = tkinter.Label(
            self.priority_frame,
            text="Ticket Priority",
            font=("Arial", 14, "bold"),
            bg="white",
            fg="#1F2937"
        )
        priority_title.pack(anchor="w", padx=20, pady=15)

        self.priority_bars = {}
        self.priority_values = {}
        priority_levels = ["Urgent", "High", "Medium", "Low"]

        style = ttk.Style()
        style.theme_use("clam")

        priority_colors = {
            "Urgent": "#DC2626",
            "High": "#F97316",
            "Medium": "#EAB308",
            "Low": "#16A34A"
        }

        for priority, color in priority_colors.items():
            style.configure(
                f"{priority}.Horizontal.TProgressbar",
                background=color,
                troughcolor="#E5E7EB"
            )

        for priority in priority_levels:
            priority_row = tkinter.Frame(
                self.priority_frame,
                bg="white"
            )
            priority_row.pack(fill="x", padx=20, pady=15)

            self.priority_label = tkinter.Label(
                priority_row,
                text=priority,
                font=("Arial", 11),
                bg="white",
                fg="#1F2937",
                width=10,
                anchor="w"
            )
            self.priority_label.pack(side="left")
            priority_bar = ttk.Progressbar(
                priority_row,
                length=200,
                maximum=100,
                style=f"{priority}.Horizontal.TProgressbar"
            )
            priority_bar.pack(side="left", fill="x", expand=True, padx=10)

            priority_count = tkinter.Label(
                priority_row,
                text="0", 
                font=("Arial", 11, "bold"),
                bg="white", 
                fg="#1F2937",
                width=3
            )
            priority_count.pack(side="left")

            self.priority_bars[priority] = priority_bar 
            self.priority_values[priority] = priority_count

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
            command=lambda: open_kanban_board(self.window, self.load_dashboard_count)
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
            command=lambda: open_all_tickets(self.window, self.load_dashboard_count)
        )
        self.tickets_button.pack(side="left")

# Leaving this incase I come back, but never actually did anything with this button option.

        # self.technicians_button =tkinter.Button(
        #     self.navigation_buttons,
        #     text="Technicians",
        #     font=("Arial", 11),
        #     bg = "white",
        #     fg= "#4B5563",
        #     relief="flat",
        #     borderwidth=0,
        #     padx = 12,
        #     pady = 10
        # )
        # self.technicians_button.pack(side="left")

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
            command=lambda: open_ticket_form(self.window, self.load_dashboard_count)
        )
        self.new_ticket_button.pack(side="left", padx=10)

    def load_dashboard_count(self):
        counts = get_ticket_counts()
        self.total_tickets_value.config(text=counts[0])
        self.open_tickets_value.config(text=counts[1])
        self.progress_tickets_value.config(text=counts[2])
        self.waiting_tickets_value.config(text=counts[3])
        self.resolved_tickets_value.config(text=counts[4])

        self.load_recent_tickets()
        self.load_priority_counts()

    def load_recent_tickets(self):
        for row in self.recent_tickets_table.get_children():
            self.recent_tickets_table.delete(row)
        tickets = get_recent_tickets()

        for ticket in tickets:
            technician = ticket[2] if ticket[2] else "Unassigned"

            self.recent_tickets_table.insert(
                "",
                "end",
                values=(
                    ticket[0],
                    ticket[1],
                    technician,
                    ticket[3],
                    ticket[4]
                )

            )

    def load_priority_counts(self):
        counts = get_ticket_priority_counts()
        total_tickets = get_ticket_counts()[0] or 0

        priorities = ["Urgent", "High", "Medium", "Low"]

        for index, priority in enumerate(priorities):
            count = counts[index] or 0

            if total_tickets > 0:
                percentage = (count / total_tickets) * 100
            else:
                percentage = 0

            self.priority_bars[priority]["value"] = percentage
            self.priority_values[priority].config(text=count)



setup_database()
add_default_employees()
window = tkinter.Tk()
application = HelpDeskApp(window)

window.mainloop()

#general notes spot:
#Font could be better - Can't think of the wording but something more "Professional"
#might remove the technicians part. will decide later. for now leaving it in here
#like the idea of UWW themed coloring from earlier