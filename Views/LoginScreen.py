import tkinter
from tkinter import Frame, Label, Entry, Checkbutton, Button, BooleanVar
import customtkinter as ctk

class loginFrame(ctk.CTkFrame):
    def __init__(self, *args, **kwargs): #Initialize the frame
        super().__init__(*args, **kwargs) #Initialize the root
        #initializing the grid
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(6, weight=2)
        #Login Section
        self.loginLab = ctk.CTkLabel(master = self, text = "Login", font=("Ariel", 23), text_color='black')
        self.loginLab.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

        self.loginBtn = ctk.CTkButton(master = self, text = "Login")
        self.loginBtn.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

        self.loginUser = ctk.CTkEntry(master=self, placeholder_text="Username")
        self.loginUser.grid(row=1, column=0, columnspan=2, padx=10, pady=10)
         
        self.loginPass = ctk.CTkEntry(master=self, show='*', placeholder_text="Password")
        self.loginPass.grid(row=2, column=0, columnspan=2, padx=10, pady=10)
        #Register Section

        self.registerLab = ctk.CTkLabel(master = self, text = "Register", font=("Ariel", 23), text_color='black')
        self.registerLab.grid(row=0, column=2, columnspan=10, padx=10, pady=10)
        
        self.registerLab = ctk.CTkButton(master = self, text = "Register")
        self.registerLab.grid(row=5, column=2, columnspan=2, padx=10, pady=10)
        
        self.registerUserFname = ctk.CTkEntry(master=self, placeholder_text="Firstname")
        self.registerUserFname.grid(row=1, column=2, columnspan=2, padx=10, pady=10)
        
        self.registerUserLname= ctk.CTkEntry(master=self, placeholder_text="Lastname")
        self.registerUserLname.grid(row=2, column=2, columnspan=2, padx=10, pady=10)
         
        self.registerPass = ctk.CTkEntry(master=self, show='*', placeholder_text="Password")
        self.registerPass.grid(row=3, column=2, columnspan=2, padx=10, pady=10)

        self.confirmPass = ctk.CTkEntry(master=self, show='*', placeholder_text="Confirm Password")
        self.confirmPass.grid(row =4, column=2, columnspan=2, padx=10, pady=10)




