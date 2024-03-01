import tkinter
from tkinter import Frame, Label, Entry, Checkbutton, Button, BooleanVar
import customtkinter as ctk
from Models.loginAuth import loginAuth
#NOT YET STARTED JUST A COPY OF LOGIN FOR TESTING PURPOSES!!!


class mainScreenFrame(ctk.CTkFrame):
    def __init__(self, *args, **kwargs): #Initialize the frame
        super().__init__(*args, **kwargs) #Initialize the root
        #initializing the grid
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=2)
        self.companyWidgets = {}

        #Login Section

    def placeWidgets(self,companies_followed):
        column = 0
        for company in companies_followed:
            
            companyLab = ctk.CTkLabel(master = self, text = company, font=("Ariel", 23))
            companyLab.grid(row=0, column=column, columnspan=2, padx=10, pady=10)

            followBtn = ctk.CTkButton(master = self, text = "Follow")
            followBtn.grid(row=1, column=column, columnspan=2, padx=10, pady=10)

            unfollowBtn = ctk.CTkButton(master = self, text = "Unfollow")
            unfollowBtn.grid(row=2, column=column, columnspan=2, padx=10, pady=10)
            column += 1
            self.companyWidgets[company] = {
                "label": companyLab,
                "followBtn": followBtn,
                "unfollowBtn": unfollowBtn
            }