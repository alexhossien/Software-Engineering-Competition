import tkinter
from tkinter import Frame, Label, Entry, Checkbutton, Button, BooleanVar
import customtkinter as ctk
#NOT YET STARTED JUST A COPY OF LOGIN FOR TESTING PURPOSES!!!


class FollowingFrame(ctk.CTkFrame):
    def __init__(self, *args, **kwargs): #Initialize the frame
        super().__init__(*args, **kwargs) #Initialize the root
        self.configure()
        #initializing the grid
        # self.displayLogin()
    
    def displayCompanies(self):
        fontTitle = ("yu gothic ui Regular", 25, "bold")
        fontLbl = ("yu gothic ui Regular", 15)
        col_width = 800 // 3

        # Configure the column widths for the grid
        self.columnconfigure(0, minsize=col_width)
        self.columnconfigure(1, minsize=col_width)
        self.columnconfigure(2, minsize=col_width)

        self.titleLbl = ctk.CTkLabel(master=self, text="Followed Companies", font=fontTitle)
        self.titleLbl.grid(row=0, column=1, columnspan=2, pady=(10, 20), sticky="w")

        # Sample data
        companies = [
            "Apple Inc.",
            "Microsoft Corporation",
            "Amazon.com, Inc.",
            "Tesla, Inc.",
            "Facebook, Inc."
        ]

        for i, company in enumerate(companies, start=1):
            companyLbl = ctk.CTkLabel(master=self, text=company, font=fontLbl)
            companyLbl.grid(row=i, column=1, sticky="w", pady=(10, 5))

        # Add a button at the end
        self.refreshBtn = ctk.CTkButton(master=self, text="Refresh List")
        self.refreshBtn.grid(row=len(companies) + 1, column=1, pady=(20, 10))

        for col in range(3):
            self.columnconfigure(col, weight=1)



