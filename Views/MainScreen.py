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
        self.logoutBtn = ctk.CTkButton(master = self, text = "Logout")
        self.logoutBtn.grid(row=0, column=0, columnspan=3, padx=10, pady=10, sticky='e')
        self.searchbTn = ctk.CTkButton(master = self, text = "Search")
        self.dropdownOptions = ['Search Results']
        self.searchVar = ctk.StringVar()
        self.searchEntry = ctk.CTkEntry(master=self, placeholder_text="Search Companies", width = 250, fg_color="white",
                                        height = 30, bg_color="white", font=("Ariel" , 12, ), border_color="white",
                                        text_color="black", textvariable=self.searchVar)
        
        self.searchEntry.grid(row=1, column=0, padx=10, pady=10, sticky='we', columnspan=4)
        self.resFrame = ctk.CTkScrollableFrame(master=self,orientation="horizontal", width=10)

    def placeWidgets(self,companies_followed):
        column = 0
        for company in companies_followed:
            
            companyLab = ctk.CTkLabel(master = self, text = company, font=("Ariel", 23))
            companyLab.grid(row=3, column=column, columnspan=2, padx=10, pady=10)

            followBtn = ctk.CTkButton(master = self, text = "Follow")
            followBtn.grid(row=4, column=column, columnspan=2, padx=10, pady=10)

            unfollowBtn = ctk.CTkButton(master = self, text = "Unfollow")
            unfollowBtn.grid(row=5, column=column, columnspan=2, padx=10, pady=10)
            column += 1
            self.companyWidgets[company] = {
                "label": companyLab,
                "followBtn": followBtn,
                "unfollowBtn": unfollowBtn
            }
    def dispSearchResults(self, results):
        if hasattr(self, 'resultsFrame'):
            self.resultsFrame.destroy()
        self.resultsFrame = ctk.CTkScrollableFrame(master = self,corner_radius=0, fg_color="transparent", width=100, height=50, orientation="horizontal")
        self.resultsFrame.grid(row=2, column=0, padx=10, pady=10, sticky='nsew', columnspan=4, rowspan=1)

        if not results:
            label = ctk.CTkLabel(self.resultsFrame, text="No results found")
            label.grid(row=0, column=0, padx=10, pady=10)
        else:
            for idx, result in enumerate(results):
                btn = ctk.CTkButton(maself= self.resultsFrame, text=result)
                btn.grid(row=0, column=idx, padx=15, pady=2)

    
    