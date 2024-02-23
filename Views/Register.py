import tkinter
from tkinter import Frame, Label, Entry, Checkbutton, Button, BooleanVar, PhotoImage


import customtkinter as ctk

class RegisterFrame(ctk.CTkFrame):
    def __init__(self, *args, **kwargs): #Initialize the frame
        super().__init__(*args, **kwargs) #Initialize the root
        self.configure()
        self.displayRegister()
    
    def displayRegister(self):
        fontTitle = ("yu gothic ui Regular", 25, "bold")
        fontLbl = ("yu gothic ui Regular", 15)

        self.registerLab = ctk.CTkLabel(master = self, text = "Create Account", font=fontTitle)
        self.registerLab.pack(pady=(10, 15))

        self.emailLbl = ctk.CTkLabel(master=self, text="Email", font=fontLbl)
        self.emailLbl.pack()
        self.registerEmail = ctk.CTkEntry(master=self, placeholder_text="email", width = 250)
        self.registerEmail.pack()
        
        self.UserFnameLbl = ctk.CTkLabel(master=self, text="Firstname", font=fontLbl)
        self.UserFnameLbl.pack()
        self.registerUserFname = ctk.CTkEntry(master=self, placeholder_text="Firstname", width = 250)
        self.registerUserFname.pack()
        
        self.UserLnameLbl = ctk.CTkLabel(master=self, text="Lastname", font=fontLbl)
        self.UserLnameLbl.pack()
        self.registerUserLname= ctk.CTkEntry(master=self, placeholder_text="Lastname",width = 250)
        self.registerUserLname.pack()

        self.registerPassLbl = ctk.CTkLabel(master=self, text="Password", font=fontLbl)
        self.registerPassLbl.pack()
        self.registerPass = ctk.CTkEntry(master=self,show="*", placeholder_text="Password", width = 250)
        self.registerPass.pack()
        
        self.confirmPassLbl = ctk.CTkLabel(master=self, text="Confirm Password", font=fontLbl)
        self.confirmPassLbl.pack()
        self.confirmPass = ctk.CTkEntry(master=self, show="*", placeholder_text="Confrirm Password", width = 250)
        self.confirmPass.pack(pady=10)

        self.registerBtn = ctk.CTkButton(master = self, text = "Register")
        self.registerBtn.pack(pady=(0, 25))

        self.loginBtn = ctk.CTkButton(master=self, text="Login")
        self.loginBtn.pack(pady=(20, 20))





