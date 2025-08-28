import random
import time
import datetime
import tkinter
from tkinter import *
from tkinter import ttk
from tkinter import messagebox


def main():
    root = Tk()
    app = windows1(root)
    root.mainloop()

class windows1:
    def __init__(self, master):
       self.master = master
       self.master.title("Hospital Management System")
       self.master.geometry("1350x750+0+0")
       self.frame = Frame(self.master)
       self.frame.pack()

       self.Username = StringVar()
       self.Password = StringVar()



       self.labelTitle = Label(self.frame, text="     Pharmacy Management System     ", font=('arial', 40, 'bold'), 
       bd=10, relief="sunken")
       self.labelTitle.grid(row=0, column=0, columnspan=2, pady=20)

       self.loginframe1 = Frame(self.frame, width=1000, height=300, bd= 10, relief="groove")
       self.loginframe1.grid(row=1, column=0)

       self.loginframe2 = Frame(self.frame, width=1000, height=100, bd= 10, relief="groove")
       self.loginframe2.grid(row=2, column=0, pady=15)

       self.loginframe3 = Frame(self.frame, width=1000, height=200, bd= 10, relief="groove")
       self.loginframe3.grid(row=6, column=0, pady=5)

       self.button_reg = Button(self.loginframe3, text="Patient Registration Window",state=DISABLED, font=("arial", 15, "bold"),
                                command=self.Registration_Window)
       self.button_reg.grid(row=0, column=0, padx=10, pady=10)

       self.button_Hosp = Button(self.loginframe3, text="Patient Registration Window",state=DISABLED, font=("arial", 15, "bold"),
                                command=self.Hospital_Window)
       self.button_Hosp.grid(row=0, column=1, padx=10, pady=10)

       self.button_Dr_Appt = Button(self.loginframe3, text="Patient Registration Window",state=DISABLED, font=("arial", 15, "bold"),
                                command=self.Doctor_Appt_Window)
       self.button_Dr_Appt.grid(row=1, column=0, padx=10, pady=10)

       self.button_med_stock = Button(self.loginframe3, text="Patient Registration Window",state=DISABLED, font=("arial", 15, "bold"),
                                command=self.Medicine_Stock)
       self.button_med_stock.grid(row=1, column=1, padx=10, pady=10)

       
       # Making Username and Password Frames
       
       
       self.LabelUsername = Label(self.loginframe1, text="User name", font=('arial', 20, 'bold'), bd=3)
       self.LabelUsername.grid(row=0, column=0)

       self.textUsername = Entry(self.loginframe1, font=('arial', 20, 'bold'), bd=3,textvariable=self.Username)
       self.textUsername.grid(row=0, column=1, padx=40, pady=15)


       self.LabelPassword = Label(self.loginframe1, text="Password", font=('arial', 20, 'bold'), bd=3)
       self.LabelPassword.grid(row=1, column=0)

       self.textPassword = Entry(self.loginframe1, font=('arial', 20, 'bold'),show="*", bd=3,textvariable=self.Password)
       self.textPassword.grid(row=1, column=1, padx=40, pady=15)


       self.buttonLogin = Button(self.loginframe2, text="Login", width=20, font=('arial', 18, 'bold'), command=self.login_system
                                 )
       self.buttonLogin.grid(row=0, column=0, padx=10, pady=10)

       self.button_Reset = Button(self.loginframe2, text="Reset", width=20, font=('arial', 18, 'bold'), command=self.reset
                                 )
       self.button_Reset.grid(row=0, column=3, padx=10, pady=10)
    
       self.button_Exit = Button(self.loginframe2, text="Exit", width=20, font=('arial', 18, 'bold'), command=self.exit
                                 )
       self.button_Exit.grid(row=0, column=6, padx=10, pady=10)

    def login_system(self):
        user = (self.Username.get())
        pswd = (self.Password.get())
        if (user == str("admin") and pswd == str("admin")):
            self.button_reg.config(state=NORMAL)
            self.button_Hosp.config(state=NORMAL)
            self.button_Dr_Appt.config(state=NORMAL)
            self.button_med_stock.config(state=NORMAL)
        else:
            tkinter.messagebox.showerror("Hospital Management System", "You have entered an incorrect Username or Password.")
            self.button_reg.config(state=DISABLED)
            self.button_Hosp.config(state=DISABLED)     
            self.button_Dr_Appt.config(state=DISABLED)
            self.button_med_stock.config(state=DISABLED)


            self.Username.set("")
            self.Password.set("")
            self.textUsername.focus()

    def reset(self):
            self.button_reg.config(state=DISABLED)
            self.button_Hosp.config(state=DISABLED)     
            self.button_Dr_Appt.config(state=DISABLED)
            self.button_med_stock.config(state=DISABLED)

            self.Username.set("")
            self.Password.set("")
            self.textUsername.focus()

    def exit(self):     
            self.exit = tkinter.messagebox.askyesno("Hospital Management System", "Are you sure you want to exit?")
            if self.exit > 0:
                self.master.destroy()
                return



    def Registration_Window(self):
        self.newWindow = Toplevel(self.master)
        self.app = windows2(self.newWindow)

    def Hospital_Window(self):
        self.newWindow = Toplevel(self.master)
        self.app = windows3(self.newWindow)

    def Doctor_Appt_Window(self):
        self.newWindow = Toplevel(self.master)
        self.app = windows4(self.newWindow)

    def Medicine_Stock(self):
        self.newWindow = Toplevel(self.master)
        self.app = windows5(self.newWindow)




class windows2:
    def __init__(self, master):
       self.master = master
       self.master.title("Patient Management System")
       self.master.geometry("1350x750+0+0")
       self.frame = Frame(self.master)
       self.frame.pack()


class windows3:
    def __init__(self, master):
       self.master = master
       self.master.title("Hospital Management System")
       self.master.geometry("1350x750+0+0")
       self.frame = Frame(self.master)
       self.frame.pack()

class windows4:
    def __init__(self, master):
       self.master = master
       self.master.title("Doctor Management System")
       self.master.geometry("1350x750+0+0")
       self.frame = Frame(self.master)
       self.frame.pack()

class windows5:
    def __init__(self, master):
       self.master = master
       self.master.title("Medicine System")
       self.master.geometry("1350x750+0+0")
       self.frame = Frame(self.master)
       self.frame.pack()


if __name__ == "__main__":
    main()