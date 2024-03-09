from Views import RootFrame as Rf
from Views import Login as login
from Views import MainScreen as mainScreen
from Views import Register as register
from Views import Following as following
from Views import stock_info_screen as stock_info
from Views import AllCompScreen as allComp
from Views import notifications
import customtkinter as ctk
#from .Login import loginFrame
from tkinter import *
from Models import viewedModel
class View:
    def __init__(self):
        self.rootFrame = Rf.rootFrame()
        self.frameList = {} 
        self.controller={}
        self.addFrame(login.loginFrame, "Login")
        self.addFrame(mainScreen.mainScreenFrame, "mainScreen")
        self.addFrame(register.RegisterFrame, "register")
        self.addFrame(stock_info.StockFrame, "stockInfo")
        self.addFrame(allComp.AllComp, "allComp")
        self.notificationManager = notifications.NotificationsView()

    def addFrame(self, Frame, name): #This is a helper method to add frames to the list
        self.frameList[name] = Frame(self.rootFrame, fg_color="#A2A3AA")


    def switchFrame(self, name):
        for frame_name, frame in self.frameList.items():
            frame.grid_forget()
        frame_to_show = self.frameList.get(name)
        if frame_to_show:
            for widget in frame_to_show.winfo_children():
                if isinstance(widget, ctk.CTkEntry) and widget.get() != "":
                    widget.delete(0, 'end')
            frame_to_show.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
            frame_to_show.tkraise()
        else:
            print(f"No frame with name {name} found.")
    
    def startMainLoop(self):
        self.rootFrame.mainloop()
    
    def getStockInfoController(self):
        return self.controller["stockInfo"]
