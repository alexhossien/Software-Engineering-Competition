import customtkinter as ctk
import tkinter as tk
import asyncio
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class StockFrame(ctk.CTkFrame):
    def __init__(self, master=None, controller=None, *args, **kwargs):
        super().__init__(master, *args, **kwargs)
        self.master = master
        self.controller = controller

        # Create widgets
        self.create_widgets()

    def create_widgets(self):
        # Header
        self.header_label = ctk.CTkLabel(self, text=f'{self.controller.ticker_symbol}', font=("Arial", 23))
        self.header_label.grid(row=0, column=0, sticky='w', padx=5, pady=5)

        # Get stock info from the controller
        self.fig = asyncio.run(self.controller.update_stock_data())
        stock_info = self.controller.get_stock_info()

        # Price and Change
        self.price_label = ctk.CTkLabel(self, text=f"Price: {stock_info['price']}", font=("Arial", 18))
        self.price_label.grid(row=1, column=0, sticky='w', padx=5, pady=5)

        self.change_label = ctk.CTkLabel(self, text=f"Change: {stock_info['change']} ({stock_info['percent_change']}%)", font=("Arial", 13), 
                                     text_color="green" if stock_info['change'] > 0 else "red" if stock_info['change'] < 0 else "gray")
        self.change_label.grid(row=2, column=0, sticky='w', padx=5, pady=5)

        # Graph
        self.graph_canvas = FigureCanvasTkAgg(self.fig, master=self)
        self.graph_canvas.get_tk_widget().grid(row=3, column=0, columnspan=3)

        # Other Info
        other_info = [
            f"Open: {stock_info['open_price']}",
            f"Close: {stock_info['close_price']}",
            f"High: {stock_info['high_price']}",
            f"Low: {stock_info['low_price']}",
            f"Volume: {stock_info['volume']}"
        ]

        for i, info_text in enumerate(other_info):
            row = 4 + i // 3  # Calculate the row based on the index and a maximum of 3 columns
            col = i % 3       # Calculate the column based on the index and a maximum of 3 columns

            label = ctk.CTkLabel(self, text=info_text, font=("Arial", 13))
            label.grid(row=row, column=col, sticky='w', padx=5, pady=5)
