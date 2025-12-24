from tkinter import *
from tkinter import messagebox

root= Tk()
root.geometry('400x400')

def msg():
    messagebox.showwarning("alert","stop!!VIRUS FOUND")

BUTTON= Button(root,text="scan for virus",command=msg,
               )

BUTTON.place(x=80,y=80)

root.mainloop()
