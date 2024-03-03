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
        passwordReqTxt =("Password must:\n"
                  "    - Be at least 8 characters long\n"
                  "    - Contain at least one lowercase letter\n"
                  "    - Contain at least one uppercase letter\n"
                  )
        col_width = 800 // 3 # Divide the total width by the number of columns you want to use

        # Configure the column widths for the grid
        self.columnconfigure(0, minsize=col_width)
        self.columnconfigure(1, minsize=col_width)
        self.columnconfigure(2, minsize=col_width)


        self.registerLab = ctk.CTkLabel(master = self, text = "Create Account", font=fontTitle)
        self.registerLab.grid(row=0, column=1, columnspan=2, pady=(10, 15), sticky="w")

        self.emailLbl = ctk.CTkLabel(master=self, text="Email", font=fontLbl)
        self.emailLbl.grid(row=1, column=0, sticky="e")
        self.registerEmail = ctk.CTkEntry(master=self, placeholder_text="email", width = 250)
        self.registerEmail.grid(row=1, column=1, pady=(0, 10))
        
        self.UserFnameLbl = ctk.CTkLabel(master=self, text="Firstname", font=fontLbl)
        self.UserFnameLbl.grid(row=2, column=0, sticky="e")
        self.registerUserFname = ctk.CTkEntry(master=self, placeholder_text="Firstname", width = 250)
        self.registerUserFname.grid(row=2, column=1, pady=(0, 10))
        
        self.UserLnameLbl = ctk.CTkLabel(master=self, text="Lastname", font=fontLbl)
        self.UserLnameLbl.grid(row=3, column=0, sticky="e")
        self.registerUserLname= ctk.CTkEntry(master=self, placeholder_text="Lastname",width = 250)
        self.registerUserLname.grid(row=3, column=1, pady=(0, 10))

        self.registerPassLbl = ctk.CTkLabel(master=self, text="Password", font=fontLbl)
        self.registerPassLbl.grid(row=4, column=0, sticky="e")
        self.registerPass = ctk.CTkEntry(master=self,show="*", placeholder_text="Password", width = 250)
        self.registerPass.grid(row=4, column=1, pady=(0, 10))
        
        self.confirmPassLbl = ctk.CTkLabel(master=self, text="Confirm Password", font=fontLbl)
        self.confirmPassLbl.grid(row=5, column=0, sticky="e")
        self.confirmPass = ctk.CTkEntry(master=self, show="*", placeholder_text="Confrirm Password", width = 250)
        self.confirmPass.grid(row=5, column=1)
       
        self.passwordReqLbl = ctk.CTkLabel(master=self, text=passwordReqTxt,font=("yu gothic ui Regular",10), wraplength=370)
        self.passwordReqLbl.grid(row=6, column=1,  sticky="w")

        self.registerBtn = ctk.CTkButton(master = self, text = "Register")
        self.registerBtn.grid(row=8, column=1, sticky="w", pady=(10, 50))
        # self.registerBtn.pack(pady=(0, 25))

        self.loginBtn = ctk.CTkButton(master=self, text="Login")
        self.loginBtn.grid(row=12, column=2, pady=(120, 5),padx=(0,50), sticky="e")

        for col in range(3):
            self.columnconfigure(col, weight=1)





