from Views import RootFrame as Rf
from Views import Login as login
from Views import MainScreen as mainScreen
from Views import Register as register
from Views import Following as following
import customtkinter as ctk
#from .Login import loginFrame
from tkinter import *
class View:
    def __init__(self):
        self.rootFrame = Rf.rootFrame()
        self.frameList = {} 
        
        self.addFrame(login.loginFrame, "Login")
        self.addFrame(mainScreen.mainScreenFrame, "mainScreen")
        self.addFrame(register.RegisterFrame, "register")

    def addFrame(self, Frame, name, controller=None): #This is a helper method to add frames to the list
        self.frameList[name] = Frame(self.rootFrame)
        # self.frameList[name].pack( fill="both", expand=True, padx=20, pady=20)


    def switchFrame(self, name):
        for frame_name, frame in self.frameList.items():
            if frame_name == name:
                frame=self.frameList[name]
                 # Clear all widgets in the current frame before displaying it
                
                for widget in frame.winfo_children():
                    if isinstance(widget, ctk.CTkEntry):  # Clear text in Entry widgets
                       if widget.get() != "":
                           widget.delete(0, len(widget.get()))
                frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
            else:
                frame.grid_forget()  # Hide other frames
        self.frameList[name].tkraise()

    
    def startMainLoop(self):
        self.rootFrame.mainloop()
    
