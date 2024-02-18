import RootFrame as Rf
import Login as login
#from .Login import loginFrame
from tkinter import *
class View:
    def __init__(self):
        self.rootFrame = Rf.rootFrame()
        self.frameList = {} #All of our frames to switch between go in this dictionary
        
        self.addFrame(login.loginFrame, "Login")

    def addFrame(self, Frame, name): #This is a helper method to add frames to the list
        self.frameList[name] = Frame(self.rootFrame)
        self.frameList[name].grid(row=0, column = 0, sticky = "new")

    def switchFrame(self, name):
        frame = self.frameList[name]
        frame.tkraise()
    
    def startMainLoop(self):
        self.rootFrame.mainloop()
    

view = View()
view.startMainLoop()
view.switchFrame("Login")