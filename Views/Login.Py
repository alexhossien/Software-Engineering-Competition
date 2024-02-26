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
        col_width = 800 // 3 
        # Configure the column widths for the grid
        self.columnconfigure(0, minsize=col_width)
        self.columnconfigure(1, minsize=col_width)
        self.columnconfigure(2, minsize=col_width)

        self.loginLab = ctk.CTkLabel(master=self, text="Login To Continue", font=fontTitle)
        self.loginLab.grid(row=0, column=1, columnspan=2, pady=(10, 20), sticky="w")

        
        self.emailLbl = ctk.CTkLabel(master=self, text="Email", font=fontLbl)
        self.emailLbl.grid(row=1, column=0, sticky="e", pady=(10, 5))

        self.loginEmail = ctk.CTkEntry(master=self, width=250, placeholder_text="Email")
        self.loginEmail.grid(row=1, column=1)


        self.passLbl = ctk.CTkLabel(master=self,text="Password", font=fontLbl)
        self.passLbl.grid(row=2, column=0, sticky="e", pady=(10, 5))
        self.loginPass = ctk.CTkEntry(master=self, width = 250,show="*", placeholder_text="Password")
        self.loginPass.grid(row=2, column=1)

        self.loginBtn = ctk.CTkButton(master=self, text="Login")
        self.loginBtn.grid(row=3, column=0, columnspan=2, pady=(20, 230))
        
        self.createAccLbl = ctk.CTkLabel(master=self, text="Don't have an account? Create one here")
        self.createAccLbl.grid(row=4, column=1, columnspan=2, pady=(60, 0), padx=(0, 60), sticky="e")
        self.createAccBtn = ctk.CTkButton(master=self, text="Create Account")
        self.createAccBtn.grid(row=5, column=2,sticky="w", pady=(0, 5),padx=(0,80))

        for col in range(3):
            self.columnconfigure(col, weight=1)
