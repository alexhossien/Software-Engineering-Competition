import tkinter
from tkinter import Frame, Label, Entry, Checkbutton, Button, BooleanVar
import aiohttp
import webbrowser
import customtkinter as ctk
from Models.loginAuth import loginAuth
<<<<<<< Updated upstream
from Models.current_info_model import CurrentInfo
from Models.current_news_model import CurrentNews
from Models.companyData import CompanyData
=======
from PIL import Image, ImageTk
>>>>>>> Stashed changes
#NOT YET STARTED JUST A COPY OF LOGIN FOR TESTING PURPOSES!!!


class mainScreenFrame(ctk.CTkFrame):
    def __init__(self, *args, **kwargs): #Initialize the frame
        super().__init__(*args, **kwargs) #Initialize the root
        #initializing the grid
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=2)
        self.fontTitle = ("Open Sans", 25, "bold")
        self.fontLbl = ("Open Sans", 20)
        self.fontText= ("Open sans", 12)
        self.companyWidgets = {}
        self.logoutBtn = ctk.CTkButton(master = self, text = "Logout", fg_color="red")
        self.logoutBtn.grid(row=0, column=0, columnspan=3, padx=10, pady=10, sticky='e')
        self.searchbTn = ctk.CTkButton(master = self, text = "Search")
        self.searchVar = ctk.StringVar()
        self.searchEntry = ctk.CTkEntry(master=self, placeholder_text="Search Companies", width = 250, fg_color="white",
                                        height = 30, bg_color="white", font=("Ariel" , 12 ), border_color="white",
                                        text_color="black", textvariable=self.searchVar)
        self.searchEntry.grid(row=1, column=0, padx=10, pady=10, sticky='we', columnspan=4)
        self.searchResFrame = ctk.CTkScrollableFrame(master=self,orientation="horizontal", width=10)
        self.followingFrame = ctk.CTkScrollableFrame(master=self, corner_radius=5, fg_color = "#edf2fb", width=70, height=200, 
                                                     orientation="horizontal")
        
        self.recommendedFrame = ctk.CTkScrollableFrame(master=self, corner_radius=0, fg_color="#edf2fb", width=70, height=200, orientation="horizontal")
       
    async def placeWidgets(self,tickers_followed):
        """Places the followed company widgets on the main screen."""
        if hasattr(self, 'followingFrame'):
            self.followingFrame.grid_forget()
        if tickers_followed:
            self.followingFrame.grid(row=3, column=0, padx=10, pady=10, sticky='nsew', columnspan=4, rowspan=1)
            self.followingLabel = ctk.CTkLabel(master = self.followingFrame, text = "Companies Followed", 
                                               font=self.fontTitle)
            self.followingLabel.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky='w')
            column = 0
<<<<<<< Updated upstream
            company_data = CompanyData()
            current_info = CurrentInfo()
            current_news = CurrentNews()
            for ticker in tickers_followed:
                async with aiohttp.ClientSession() as session:
                    await current_info.update(session, ticker)
                    await current_news.update(session, ticker)
                companyFrame = ctk.CTkFrame(master=self.followingFrame, corner_radius=10, fg_color="#B1B1B1")
                companyFrame.grid(row=1, column=column, padx=10, pady=5, columnspan=1)
                companyFrame.grid_propagate(False)  # Prevent the frame from resizing to fit its contents
                companyFrame.configure(width=230, height=130)  # Set a fixed size for each company frame
                companyLab = ctk.CTkLabel(master=companyFrame, text=company_data.convTickersToName([ticker])[0], font=self.fontLbl, text_color="black")
=======
            for company in companies_followed:
                companyFrame = ctk.CTkFrame(master=self.followingFrame, corner_radius=10, fg_color="#c9cad4")
                companyFrame.grid(row=1, column=column, padx=10, pady=5, columnspan=1)
                companyFrame.grid_propagate(False)  # Prevent the frame from resizing to fit its contents
                companyFrame.configure(width=230, height=130)  # Set a fixed size for each company frame
                companyLab = ctk.CTkLabel(master=companyFrame, text=company, font=self.fontLbl, text_color="black")
>>>>>>> Stashed changes
                companyLab.place(relx=0.05, rely=0.1, anchor="w")
                curentPrice = ctk.CTkLabel(master=companyFrame, text="Stock Price: " + str(current_info.get_price(ticker)), font=self.fontText, text_color="black")
                curentPrice.place(relx=0.5, rely=0.3, anchor="center")
                latestNews = ctk.CTkLabel(master=companyFrame, text="Latest News: " + str(current_news.get_titles(ticker)[0]) if len(current_news.get_titles(ticker)) > 0 else '', font=self.fontText, text_color="blue")
                if len(current_news.get_titles(ticker)) > 0:
                    latestNews.bind("<Button-1>", lambda e: webbrowser.open_new(str(current_news.get_urls(ticker)[0])))
                latestNews.place(relx=0.5, rely=0.5, anchor="center")
                viewMoreBtn = ctk.CTkButton(master=companyFrame, text="view more", 
                                            corner_radius=5, width =10)
                viewMoreBtn.place(relx=0.5, rely=0.7, anchor="center")
                unfollowBtn = ctk.CTkButton(master=companyFrame, text="Unfollow",  corner_radius=15,fg_color="red", width =8, height=8)
                unfollowBtn.place(relx=0.95, rely=0.1, anchor="e")
                column += 1
                self.companyWidgets[ticker] = {
                    "label": companyLab,
                    "Btn": unfollowBtn
                }
    async def placeRecWidgets(self,tickers_followed):
        """Places the recommended company widgets on the main screen."""
        if hasattr(self, 'recommendedFrame'):
            self.recommendedFrame.destroy()
        self.recommendedFrame = ctk.CTkScrollableFrame(master=self, corner_radius=0, fg_color="#edf2fb", width=70, height=200, orientation="horizontal")
        self.recommendedFrame.grid(row=4, column=0, padx=10, pady=10, sticky='nsew', columnspan=4, rowspan=1)

        self.recLabel = ctk.CTkLabel(master = self.recommendedFrame, text = "Recommended Companies", font=self.fontTitle)
        self.recLabel.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky='w')
        column = 1
<<<<<<< Updated upstream
        company_data = CompanyData()
        current_info = CurrentInfo()
        current_news = CurrentNews()
        for ticker in tickers_followed:
            async with aiohttp.ClientSession() as session:
                await current_info.update(session, ticker)
                await current_news.update(session, ticker)
            companyFrame = ctk.CTkFrame(master=self.recommendedFrame, corner_radius=10, fg_color="#B1B1B1")
            companyFrame.grid(row=1, column=column, padx=10, pady=5, columnspan=1)
            companyFrame.grid_propagate(False)  # Prevent the frame from resizing to fit its contents
            companyFrame.configure(width=230, height=130)
            companyLab = ctk.CTkLabel(master=companyFrame, text=company_data.convTickersToName([ticker])[0], font=self.fontLbl, text_color="black")
=======
        for company in companies_followed:
            companyFrame = ctk.CTkFrame(master=self.recommendedFrame, corner_radius=10, fg_color="#c9cad4")
            companyFrame.grid(row=1, column=column, padx=10, pady=5, columnspan=1)
            companyFrame.grid_propagate(False)  # Prevent the frame from resizing to fit its contents
            companyFrame.configure(width=230, height=130)
            companyLab = ctk.CTkLabel(master=companyFrame, text=company, font=self.fontLbl)
>>>>>>> Stashed changes
            companyLab.place(relx=0.05, rely=0.1, anchor="w")
            curentPrice = ctk.CTkLabel(master=companyFrame, text="Price: " + str(current_info.get_price(ticker)), font=self.fontText, text_color="black")
            curentPrice.place(relx=0.5, rely=0.3, anchor="center")
            latestNews = ctk.CTkLabel(master=companyFrame, text="Latest News: " + str(current_news.get_titles(ticker)[0]) if len(current_news.get_titles(ticker)) > 0 else '', font=self.fontText, text_color="blue")
            if len(current_news.get_titles(ticker)) > 0:
                latestNews.bind("<Button-1>", lambda e: webbrowser.open_new(str(current_news.get_urls(ticker)[0])))
            latestNews.place(relx=0.5, rely=0.5, anchor="center")
            viewMoreBtn = ctk.CTkButton(master=companyFrame, text="view more", corner_radius=5, width =10)
            viewMoreBtn.place(relx=0.5, rely=0.7, anchor="center")
            followBtn = ctk.CTkButton(master=companyFrame, text="Follow",  corner_radius=15,text_color="#0dabf0", width =8, height=8,
                                     fg_color="transparent", border_color="#0dabf0", border_width=2)
            followBtn.place(relx=0.95, rely=0.1, anchor="e")
            column += 1
            self.companyWidgets[ticker] = {
                "label": companyLab,
                "Btn": followBtn
            }
    def dispSearchResults(self, results):
        """Displays the search results on the main screen."""
        if hasattr(self, 'searchResFrame'):
             self.searchResFrame.grid_forget()
        self.searchResFrame = ctk.CTkScrollableFrame(master = self,corner_radius=0, fg_color="transparent", width=100, height=50, orientation="horizontal")
        self.searchResFrame.grid(row=2, column=0, padx=10, pady=10, sticky='nsew', columnspan=4, rowspan=1)
        if not results:
            label = ctk.CTkLabel(master=self.searchResFrame, text="No results found")
            label.grid(row=0, column=0, padx=10, pady=10)
        else:
            for idx, result in enumerate(results):
                btn = ctk.CTkButton(master= self.searchResFrame, text=result)
                btn.grid(row=0, column=idx, padx=15, pady=2)
    
    


    
    