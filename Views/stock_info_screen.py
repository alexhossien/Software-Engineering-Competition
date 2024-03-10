"""frame for stock info page"""
import webbrowser
import math
import customtkinter as ctk
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.backends.backend_tkagg import NavigationToolbar2Tk
from Models.companyData import CompanyData

class StockFrame(ctk.CTkScrollableFrame):
    """Class for stock info page frame"""
    def __init__(self, *args, **kwargs):
        """Initialise the class"""
        super().__init__(*args, **kwargs)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_rowconfigure(0, weight=1)
        #self.configure(
        self.newsFont = ("Open Sans", 12)
        self.symbol = None
        self.fontTitle = ("Open Sans", 25, "bold")
        self.fontLbl = ("Open Sans", 20)
        self.fontText= ("Open sans", 15)
        # self.main_frame = ctk.CTkScrollableFrame(self, width=900, height=700, fg_color="#A2A3AA")
        # self.main_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        # Create widgets
        # self.create_widgets()
    
    def disp_followed(self, text):
        """Display followed companies"""
        if text == "Follow":
            self.followedorUnfollowBtn = ctk.CTkButton(master=self, text=text, text_color="blue", corner_radius=15,
                                     fg_color="transparent", border_color="blue", border_width=4)
        else:
            self.followedorUnfollowBtn = ctk.CTkButton(master=self, text=text, corner_radius=15,fg_color="red")
        self.followedorUnfollowBtn.grid(row=0, column=2, sticky='e', padx=5, pady=5)
        
    def disp_widgets(self, stock_info, news_info, graph, sentiment_analyser, predicted_price):
        """Create widgets and layout for the frame"""
        """remove current widgets and create new ones"""
        for widget in self.winfo_children():
            widget.grid_remove()
        # self.main_frame = ctk.CTkScrollableFrame(self, width=850, height=650, fg_color="#A2A3AA")
        # self.main_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        self.back_button = ctk.CTkButton(master=self, text="Back", fg_color="blue")
        self.back_button.grid(row=0, column=3, sticky='e', padx=5, pady=5)
        # Header
        print('Symbol = ' + str(self.symbol))
        print('price = ' + str(stock_info['price']))
        comp_data = CompanyData()
        self.header_label = ctk.CTkLabel(master = self, 
                                         text=f'{comp_data.convTickersToName([self.symbol])[0]} ({self.symbol})',
                                         font=self.fontTitle)
        self.header_label.grid(row=0, column=0, sticky='nsew', padx=5, pady=5)

        # Get stock info from the controller
        # fig = self.controller.update_stock_data()
        # stock_info = self.controller.get_stock_info()
        # news_info = self.controller.get_news_info()

        # Price and Change
        self.price_label = ctk.CTkLabel(master = self,
                                        text=f"Current Price: {stock_info['price']}",
                                        font=self.fontLbl)
        self.price_label.grid(row=1, column=0, sticky='w', padx=5, pady=5)

        self.change_label = ctk.CTkLabel(master = self,
                                         text=f"Change: {stock_info['change']}"
                                         +f"({stock_info['percent_change']}%)",
                                         font=self.fontLbl,
                                     text_color="green" if stock_info['change'] > 0
                                     else "red" if stock_info['change'] < 0 else "gray")
        self.change_label.grid(row=1, column=1, stick='w', padx=5, pady=5)

        # Graph
        self.graph_canvas = FigureCanvasTkAgg(graph, master=self)
        graph_widget = self.graph_canvas.get_tk_widget()
        graph_widget.grid(row=2, column=0, columnspan=3, sticky='w', padx=5, pady=5)

        # Graph Toolbar
        toolbar_frame = ctk.CTkFrame(master=self)
        toolbar_frame.grid(row=3, column=0, columnspan=3, sticky='w')

        toolbar = NavigationToolbar2Tk(self.graph_canvas, toolbar_frame)
        toolbar.pack(side=ctk.BOTTOM, fill=ctk.X)

        # Other Info
        p_price = str(round(predicted_price['predicted_close'], 2))
        other_info = [
            f"Open: {stock_info['open_price']}",
            f"Close:{stock_info['close_price']}",
            f"High: {stock_info['high_price']}",
            f"Low: {stock_info['low_price']}",
            f"Volume: {stock_info['volume']}",
            f"Predicted Price: {p_price}"
        ]

        self.otherInfoFrames = ctk.CTkFrame(self, corner_radius=5, fg_color="#edf2fb", width=5, height=20)
        self.otherInfoFrames.grid(row=2, column=2, columnspan=1,rowspan=2,sticky='e', padx=0, pady=5)
        row =0
        for i, info_text in enumerate(other_info):
            # display_row = i // 3  # Calculate the row based on the index and a maximum of 3 columns
            # col = i % 3           # Calculate the column based on the index and a maximum of 3 columns
            self.otherInfoFrame = ctk.CTkFrame(master=self.otherInfoFrames, corner_radius=10, fg_color="#edf2fb", width=850 // 3, height=20)
            self.otherInfoFrame.grid(row=row, column=0, sticky='w', padx=2, pady=2)
            self.info_label = ctk.CTkLabel(master=self.otherInfoFrame, text=info_text, font=self.fontText)
            self.info_label.grid(row=0, column=0, sticky='w', padx=2, pady=2)
            row+=1

        self.newsScroll = ctk.CTkScrollableFrame(master=self, corner_radius=5, fg_color="#edf2fb", orientation='vertical', width=825, height=200) 
        self.newsScroll.grid(row=5, column=0, columnspan=6,sticky='nsew', padx=5, pady=5, rowspan=8)
        self.latestNewsLabel = ctk.CTkLabel(master=self.newsScroll, text="Latest News", font=self.fontTitle)
        self.latestNewsLabel.grid(row=0, column=0, sticky='w', padx=5, pady=5)

        for i in range(1,len(news_info.get('titles'))):
            self.newsFrame = ctk.CTkScrollableFrame(master=self.newsScroll, corner_radius=10, 
                                                   fg_color="#B1B1B1", width=880, height=150, orientation='horizontal')
            self.newsFrame.grid(row=i, column=0, sticky='nsew', padx=5, pady=5)

            self.newsFrame.bind("<1>", lambda e, i=i: webbrowser.open_new(str(news_info.get('urls')[i])))

            self.header_label = ctk.CTkLabel(master=self.newsFrame, text=news_info.get('titles')[i], font=self.fontLbl, text_color="blue")
            self.header_label.grid(row=0, column=0, sticky='w', padx=5, pady=0)

            self.header_label.bind("<1>", lambda e, i=i: webbrowser.open_new(str(news_info.get('urls')[i])))
           
            self.main_label = ctk.CTkLabel(master=self.newsFrame, text="Summary: "+news_info.get('summaries')[i], font=self.fontText)
            self.main_label.grid(row=1, column=0, sticky='w', padx=5, pady=0)
            self.main_label.bind("<1>", lambda e, i=i: webbrowser.open_new(str(news_info.get('urls')[i])))
            self.url_label = ctk.CTkLabel(master=self.newsFrame, text="\n Source:" + 
                                           news_info.get('urls')[i], font=("Open Sans", 10), text_color="blue")

            self.url_label.grid(row=4, column=0, sticky='w', padx=5)
            self.url_label.bind("<1>", lambda e, i=i: webbrowser.open_new(str(news_info.get('urls')[i])))
            print(news_info.get('sources')[i])
            self.footer_label = ctk.CTkLabel(master=self.newsFrame, text="Published: " 
                                                    + news_info.get('times_published')[i][6:8] + '/'
                                                    + news_info.get('times_published')[i][4:6] + '/'
                                                    + news_info.get('times_published')[i][:4] + ' '
                                                    + news_info.get('times_published')[i][9:11] + ':'
                                                    + news_info.get('times_published')[i][11:13],
                                        font=self.fontText)
            self.footer_label.grid(row=2, column=0, sticky='w', padx=5, pady=0)
            self.footer_label.bind("<1>", lambda e, i=i: webbrowser.open_new(str(news_info.get('urls')[i])))

            sentiment_score = sentiment_analyser.get_sentiment(str(news_info.get('urls')[i]))

            if sentiment_score == 404:
                colour = 'gray'
            elif sentiment_score > 0:
                colour = 'green'  # Positive sentiment
            elif sentiment_score < 0:
                colour = 'red'    # Negative sentiment
            else:
                colour = 'black'  # Neutral sentiment

            label_text = f'{"XX" if sentiment_score == 404 else sentiment_score} ({sentiment_analyser.phrase_generator(sentiment_score)})'
            self.sentiment_label = ctk.CTkLabel(master=self.newsFrame, text=label_text, text_color=colour)
            self.sentiment_label.grid(row=3, column=0, sticky='w', padx=5, pady=5)
