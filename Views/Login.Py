import tkinter
from tkinter import Frame, Label, Entry, Checkbutton, Button, BooleanVar
import customtkinter as ctk

class loginFrame(Frame):
    def __init__(self, *args, **kwargs): #Initialize the frame
        super().__init__(*args, **kwargs) #Initialize the root
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=2)
        #Login Section
        self.loginLab = ctk.CTkLabel(master = self, text = "Login", font=("Helvetica", 23))
        self.loginLab.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

        self.loginBtn = ctk.CTkButton(master = self, text = "Login", command = loginFunction(self))
        self.loginBtn.grid(row=1, column=0, columnspan=2, padx=10, pady=10)
        #Register Section

        self.registerLab = ctk.CTkLabel(master = self, text = "Register", font=("Helvetica", 23))
        self.registerLab.grid(row=0, column=2, columnspan=10, padx=10, pady=10)
        
        self.registerLab = ctk.CTkButton(master = self, text = "Register", command = loginFunction(self))
        self.registerLab.grid(row=1, column=2, columnspan=2, padx=10, pady=10)
def loginFunction(self):
    return 0 