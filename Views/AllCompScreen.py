import tkinter
import aiohttp
import webbrowser

import customtkinter as ctk
from customtkinter import CTkFont

from tkinter import Frame, Label, Entry, Checkbutton, Button, BooleanVar, PhotoImage
from Models.current_info_model import CurrentInfo
from Models.current_news_model import CurrentNews
from Models.companyData import CompanyData

import customtkinter as ctk

class AllComp(ctk.CTkScrollableFrame):
    def __init__(self, *args, **kwargs): #Initialize the frame
        super().__init__(*args, **kwargs) #Initialize the root
        self.configure()
        self.widgets= {}
        self.fontTitle = ("Open Sans", 25, "bold")
        self.fontLbl = ("Open Sans", 18)
        self.fontText= ctk.CTkFont(family="Open sans", size=12, underline=True)
        self.backBtn = ctk.CTkButton(master = self, text = "Back")
        self.backBtn.grid(row=0, column=0, padx=10, pady=10, sticky='e')
        #initializing the grid
    
    async def disp_all_companies(self, companies):
        # company_data = CompanyData()
        self.allCompLabel = ctk.CTkLabel(master=self, text="All Companies", font=self.fontTitle)
        self.allCompLabel.grid(row=0, column=0, padx=10, pady=10, sticky='w')
        current_info = CurrentInfo()
        current_news = CurrentNews()
        """Displays all the companies."""
        row = 1
        for compName,ticker in companies.items():
                print(current_info.get_price(ticker))
                async with aiohttp.ClientSession() as session:
                    await current_info.update(session, ticker)
                    await current_news.update(session, ticker)
                companyFrame = ctk.CTkFrame(master=self, corner_radius=10, fg_color="#edf2fb")
                companyFrame.grid(row=row, column=0, padx=10, pady=5, columnspan=1)
                companyFrame.grid_propagate(False)  # Prevent the frame from resizing to fit its contents
                companyFrame.configure(width=900, height=150)  # Set a fixed size for each company frame
                companyLab = ctk.CTkLabel(master=companyFrame, text=compName, font=self.fontTitle, text_color="black")
                companyLab.place(relx=0.01, rely=0.1, anchor="w")
                curentPrice = ctk.CTkLabel(master=companyFrame, text="Stock Price: " + str(current_info.get_price(ticker)),font=self.fontLbl, text_color="black")
                curentPrice.place(relx=0.01, rely=0.3, anchor="w")
                latestNews = ctk.CTkLabel(master=companyFrame, font=self.fontText, text="Latest News: " + str(current_news.get_titles(ticker)[0]) if len(current_news.get_titles(ticker)) > 0 else
                                           "No news Available ", wraplength=850, text_color="blue")
                if len(current_news.get_titles(ticker)) > 0:
                    latestNews.bind("<1>", lambda e, ticker=ticker: webbrowser.open_new(str(current_news.get_urls(ticker)[0])))
                latestNews.place(relx=0.01, rely=0.5, anchor="w")
                viewMoreBtn = ctk.CTkButton(master=companyFrame, text="view more", 
                                            corner_radius=5, width =10)
                viewMoreBtn.place(relx=0.5, rely=0.8, anchor="center")
                # unfollowBtn = ctk.CTkButton(master=self, text="Unfollow",  corner_radius=15,fg_color="red", width =8, height=8)
                # unfollowBtn.place(relx=0.95, rely=0.1, anchor="e")
                row += 1
                self.widgets[ticker] = {
                    "label": companyLab,
                    # "Btn": unfollowBtn,
                    "viewMoreBtn": viewMoreBtn
                }