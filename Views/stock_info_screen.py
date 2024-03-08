"""frame for stock info page"""
import webbrowser
import customtkinter as ctk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


class StockFrame(ctk.CTkFrame):
    """Class for stock info page frame"""
    def __init__(self, *args, **kwargs):
        """Initialise the class"""
        super().__init__(*args, **kwargs)
        #self.configure()
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=2)
        self.symbol = None
        # Create widgets
        # self.create_widgets()
        
    def placew(self): #Testing
        print('here')
        self.mainFrame = ctk.CTkFrame(master = self)
        self.mainFrame.grid(row=0, column=0, padx = 20, pady = 20, sticky = 'nsew')
        self.header_label = ctk.CTkLabel(master = self.mainFrame, 
                                         text='text',
                                         font=("Arial", 23))
        self.header_label.grid(row=0, column=0, sticky='w', padx=5, pady=5)
    def disp_widgets(self, stock_info, news_info, graph):
        """Create widgets and layout for the frame"""
        """remove current widgets and create new ones"""
        for widget in self.winfo_children():
            widget.grid_remove()
        self.back_button = ctk.CTkButton(master=self, text="Back", fg_color="blue")
        self.back_button.grid(row=0, column=1, sticky='e', padx=5, pady=5)
        # Header
        print('Symbol = ' + str(self.symbol))
        print('price = ' + str(stock_info['price']))
        self.header_label = ctk.CTkLabel(master = self, 
                                         text=f'{self.symbol}',
                                         font=("Arial", 23))
        self.header_label.grid(row=0, column=0, sticky='w', padx=5, pady=5)

        # Get stock info from the controller
        # fig = self.controller.update_stock_data()
        # stock_info = self.controller.get_stock_info()
        # news_info = self.controller.get_news_info()

        # Price and Change
        self.price_label = ctk.CTkLabel(master = self,
                                        text=f"{stock_info['price']}",
                                        font=("Arial", 18))
        self.price_label.grid(row=1, column=0, sticky='w', padx=5, pady=5)

        self.change_label = ctk.CTkLabel(master = self,
                                         text=f"{stock_info['change']}"
                                         +f" ({stock_info['percent_change']}%)",
                                         font=("Arial", 13),
                                     text_color="green" if stock_info['change'] > 0
                                     else "red" if stock_info['change'] < 0 else "gray")
        self.change_label.grid(row=2, column=0, stick='w', padx=5, pady=5)

        # Graph
        self.graph_canvas = FigureCanvasTkAgg(graph, master=self)
        graph_widget = self.graph_canvas.get_tk_widget()
        graph_widget.grid(row=1, column=0, sticky='w', padx=5, pady=5)

        # Other Info
        other_info = [
            f"Open {stock_info['open_price']}",
            f"Close {stock_info['close_price']}",
            f"High {stock_info['high_price']}",
            f"Low {stock_info['low_price']}",
            f"Volume {stock_info['volume']}"
        ]

        for i, info_text in enumerate(other_info):
            display_row = 4 + i // 3  # Calculate the row based on the index and a maximum of 3 columns
            col = i % 3       # Calculate the column based on the index and a maximum of 3 columns
            print(display_row, col)
            self.info_label = ctk.CTkLabel(self, text=info_text, font=("Arial", 13))
            self.info_label.grid(row=display_row, column=col, sticky='w', padx=5, pady=5)

        for i in range(len(news_info.get('titles'))):
            display_row = 7 + 4*i
            col = 0

            self.header_label = ctk.CTkLabel(self,
                                             text=news_info.get('titles')[i],
                                             font=("Arial", 19), text_color="blue")
            self.header_label.grid(row= display_row+1, column=col, sticky='w', padx=5, pady=5)
            self.header_label.bind("<1>", lambda e, i=i : webbrowser.open_new(str(news_info.get('urls')[i])))
            self.main_label = ctk.CTkLabel(self,
                                           text=news_info.get('summaries')[i] + " "
                                           + news_info.get('urls')[i], font=("Arial", 14))
            self.main_label.grid(row=display_row+2, column=col, sticky='w', padx=5, pady=5)
            self.footer_label = ctk.CTkLabel(self, 
                                             text=news_info.get('sources')[i] + " " 
                                             + news_info.get('times_published')[i][6:8] + '/'
                                             + news_info.get('times_published')[i][4:6] + '/'
                                             + news_info.get('times_published')[i][:4] + ' '
                                             + news_info.get('times_published')[i][9:11] + ':'
                                             + news_info.get('times_published')[i][11:13],
                                             font=("Arial",11))
            self.footer_label.grid(row = display_row+3, column = col, sticky = 'w', padx = 5, pady=5)