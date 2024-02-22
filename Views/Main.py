from Views import RootFrame as Rf
from Views import LoginScreen as login
from Views import MainScreen as mainScreen
#from .Login import loginFrame
from tkinter import *
class View:
    def __init__(self):
        self.rootFrame = Rf.rootFrame()
        self.frameList = {} #All of our frames to switch between go in this dictionary
        
        self.addFrame(login.loginFrame, "Login")
        self.addFrame(mainScreen.mainScreenFrame, "mainScreen")
    def addFrame(self, Frame, name): #This is a helper method to add frames to the list
        self.frameList[name] = Frame(self.rootFrame)
        self.frameList[name].grid(row=0, column = 0, sticky = "new")

    def switchFrame(self, name):
        for frame_name, frame in self.frameList.items():
            if frame_name == name:
                frame.grid() 
            else:
                frame.grid_remove()  # Hide other frames

        self.frameList[name].tkraise()
    
    def startMainLoop(self):
        self.rootFrame.mainloop()
    
