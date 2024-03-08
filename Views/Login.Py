import tkinter
from tkinter import Frame, Label, Entry, Checkbutton, Button, BooleanVar, PhotoImage

import customtkinter as ctk

class loginFrame(ctk.CTkFrame):
    def __init__(self, *args, **kwargs): #Initialize the frame
        super().__init__(*args, **kwargs) #Initialize the root
        self.configure()
        #initializing the grid
        self.displayLogin()

    def displayLogin(self):
        fontTitle = ("yu gothic ui Regular", 25, "bold")
        fontLbl = ("yu gothic ui Regular", 15)
        screenWidth = self.winfo_screenwidth()
        colWidth = screenWidth // 3
        # Configure the column widths for the grid
        self.grid_columnconfigure(0, weight=colWidth)
        self.grid_columnconfigure(1, weight=colWidth)
        self.grid_columnconfigure(2, weight=colWidth)

        self.loginLab = ctk.CTkLabel(master=self, text="Login To Continue", font=fontTitle)
        self.loginLab.grid(row=0, column=1,   sticky="w", pady=(20, 10), padx=(0, 60))

        
        self.emailLbl = ctk.CTkLabel(master=self, text="Email", font=fontLbl)
        self.emailLbl.grid(row=1, column=0, sticky="e", pady=(0, 5))

        self.loginEmail = ctk.CTkEntry(master=self, width=250, placeholder_text="Email")
        self.loginEmail.grid(row=1, column=1)

        self.passLbl = ctk.CTkLabel(master=self,text="Password", font=fontLbl)
        self.passLbl.grid(row=2, column=0, sticky="e", pady=(10, 5))
        self.loginPass = ctk.CTkEntry(master=self, width = 250,show="*", placeholder_text="Password")
        self.loginPass.grid(row=2, column=1)

        self.loginBtn = ctk.CTkButton(master=self, text="Login")
        self.loginBtn.grid(row=3, column=0, columnspan=2, pady=(20, 230))
        
        self.createAccLbl = ctk.CTkLabel(master=self, text="Don't have an account? Create one here")
        self.createAccLbl.grid(row=9, column=2,  sticky="e",  pady=(60, 0), padx=(0, 60),)
        self.createAccBtn = ctk.CTkButton(master=self, text="Create Account")
        self.createAccBtn.grid(row=10, column=2,sticky="e",  pady=(0, 5),padx=(0,80) )
# 
#
        for col in range(3):
            self.columnconfigure(col, weight=1)
