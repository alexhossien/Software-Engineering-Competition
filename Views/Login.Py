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
        self.loginLab = ctk.CTkLabel(master=self, text="Login To Continue", font=fontTitle)
        self.loginLab.pack(pady=(10, 20))
        
        self.emailLbl = ctk.CTkLabel(master=self, text="Email", font=fontLbl)
        self.emailLbl.pack(pady=(10, 5))
        self.loginEmail = ctk.CTkEntry(master=self, width=250, placeholder_text="Email")
        self.loginEmail.pack()

        self.passLbl = ctk.CTkLabel(master=self,text="Password", font=fontLbl)
        self.passLbl.pack()
        self.loginPass = ctk.CTkEntry(master=self, width = 250,show="*", placeholder_text="Password")
        self.loginPass.pack()

        self.loginBtn = ctk.CTkButton(master=self, text="Login")
        self.loginBtn.pack(pady=(20, 160))
        
        self.createAccLbl = ctk.CTkLabel(master=self, text="Don't have an account? Create one here")
        self.createAccLbl.pack()
        self.createAccBtn = ctk.CTkButton(master=self, text="Create Account", height=10,width = 10, font=("yu gothic ui Regular", 10))
        self.createAccBtn.pack()
        


    #