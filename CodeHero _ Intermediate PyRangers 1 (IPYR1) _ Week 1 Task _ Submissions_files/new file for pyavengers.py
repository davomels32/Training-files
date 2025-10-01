import tkinter
from tkinter import *


def geo():
    print("List all the boys in class today")


window = tkinter.Tk()
window.title("CodeHero")
window.geometry("300x400")  # adding the default screen size
window.iconbitmap("class.ico")


p1 = Frame(window)
p2 = Frame(window)
p1.grid(row=0, column = 0, sticky = "nsew")
p2.grid(row=0, column = 0, sticky = "nsew")

l1 = Label (p1, text = "Page1", font = 20)
l1.pack(pady = 30)
l2 = Label (p2, text = "Page2", font= 30)
l2.pack(pady = 40)

l1.tkraise()


window.mainloop()