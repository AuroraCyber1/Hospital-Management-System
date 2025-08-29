import random
import time
import datetime
from tkinter import *
from tkinter import ttk
import tkinter.messagebox

class Registration:
    def __init__(self, root):
        self.root = root
        self.root.title("Patient Registration")
        self.root.geometry("1350x750+0+0")
        self.root.config(background='black')



        title = Label(self.root, text="Member Registration form", font=("monotype corsiva", 30, "bold"), bd=5, 
                      relief=GROOVE, bg="#e6005c", fg="#000000")
        title.pack(side=TOP, fill=X)



if __name__ == '__main__':
    root = Tk()
    application = Registration(root)
    root.mainloop()
        