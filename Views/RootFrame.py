from tkinter import Tk
import customtkinter as ctk


class rootFrame(ctk.CTk):
    def __init__(self):
        super().__init__()
        start_width = 1000
        min_width = 300
        start_height = 730
        min_height = 250
        self.resizable(False, False)
        self.geometry(f"{start_width}x{start_height}")
        self.minsize(width=min_width, height=min_height)
        self.title("TKinter MVC Multi-frame GUI")
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        ctk.set_appearance_mode("light")

