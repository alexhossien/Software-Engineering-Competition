import tkinter as tk
from Models.currentInfoModel import CurrentInfo
from Models.stockGraphModel import StockGraph
import asyncio
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class StockFrame(tk.Frame):
    def __init__(self, master=None, ticker_symbol="", *args, **kwargs):
        super().__init__(master, *args, **kwargs)
        self.master = master
        self.ticker_symbol = ticker_symbol

        # Initialize stock info and graph models
        self.info = CurrentInfo()
        self.graph = StockGraph()

        # Retrieve stock data
        self.update_stock_data()

        # Create widgets
        self.create_widgets()

    def update_stock_data(self):
        # Run asynchronous tasks to update stock data
        async def update_data():
            await self.info.update(self.ticker_symbol)
            fig = await self.graph.update(self.ticker_symbol)
            return fig

        loop = asyncio.get_event_loop()
        self.fig = loop.run_until_complete(update_data())

    def create_widgets(self):
        # Header
        self.header_label = tk.Label(self, text=f'{self.ticker_symbol}', font=("Arial", 23))
        self.header_label.grid(row=0, column=0, sticky='w', padx=5, pady=5)

        # Price and Change
        price = self.info.getPrice(self.ticker_symbol)
        change = self.info.getChange(self.ticker_symbol)
        percent_change = self.info.getChangePercent(self.ticker_symbol)

        self.price_label = tk.Label(self, text=f"Price: {price}", font=("Arial", 18))
        self.price_label.grid(row=1, column=0, sticky='w', padx=5, pady=5)

        self.change_label = tk.Label(self, text=f"Change: {change} ({percent_change}%)", font=("Arial", 13), 
                                     fg="green" if change > 0 else "red" if change < 0 else "gray")
        self.change_label.grid(row=2, column=0, sticky='w', padx=5, pady=5)

        # Graph
        self.graph_canvas = FigureCanvasTkAgg(self.fig, master=self)
        self.graph_canvas.get_tk_widget().grid(row=3, column=0, columnspan=3)

        # Other Info
        other_info = [
            f"Open: {self.info.getOpen(self.ticker_symbol)}",
            f"Close: {self.info.getPreviousClose(self.ticker_symbol)}",
            f"High: {self.info.getHigh(self.ticker_symbol)}",
            f"Low: {self.info.getLow(self.ticker_symbol)}",
            f"Volume: {self.info.getVolume(self.ticker_symbol)}"
        ]

        for i, info_text in enumerate(other_info):
            row = 4 + i // 3  # Calculate the row based on the index and a maximum of 3 columns
            col = i % 3       # Calculate the column based on the index and a maximum of 3 columns

            label = tk.Label(self, text=info_text, font=("Arial", 13))
            label.grid(row=row, column=col, sticky='w', padx=5, pady=5)

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Stock Information")

    # Create StockFrame instance with AAPL ticker symbol
    stock_frame = StockFrame(root, ticker_symbol="MSFT")
    stock_frame.pack(fill=tk.BOTH, expand=True)

    root.mainloop()
