import tkinter
from tkinter import *


def geo ():
    print ("List all the boys in class today")
    


window= tkinter.Tk()
window.title("CodeHero")
window.geometry("300x400") #adding the default screen size
window.iconbitmap("class.ico")


my_menu = Menu(window)
window.config(menu =my_menu)

file_menu = Menu(my_menu)
my_menu.add_cascade(label="File", menu=file_menu)
file_menu.add_command(label="NEW", command=geo)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=window.quit)

edit_menu = Menu(my_menu)
my_menu.add_cascade(label="Edit", menu=file_menu)
edit_menu.add_cascade(label="NEW", command=geo)
edit_menu.add_separator()
edit_menu.add_cascade(label="Exit", command=window.quit)


page1 = Frame(window)
page2 = Frame(window)
page3 = Frame(window)


page1.grid(row=0, column = 0, sticky = "nsew")
page2.grid(row=0, column = 0, sticky = "nsew")
page3.grid(row=0, column = 0, sticky = "nsew")

lb1 =Label (page1, text ="This is page 1", font=23)
lb1.pack(pady= 20)

lb2 =Label (page2, text ="This is page 2", font=20)
lb2.pack(pady = 30)

lb3 =Label (page3, text ="This is page 3", font=30)
lb3.pack(pady = 50)

but = Button(page1, text= "Page 2", command= lambda: page2.tkraise(), font= 10)
but.pack()

but2 = Button(page2, text= "Back", command= lambda: page1.tkraise(), font= 10)
but2.pack()

but3 = Button(page2, text= "Page 3", command= lambda: page3.tkraise(), font= 10)
but3.pack()

but4 = Button(page3, text= "Page 1", command= lambda: page1.tkraise(), font= 10)
but4.pack()

but5 = Button(page3, text= "Back", command= lambda: page2.tkraise(), font= 10)
but5.pack()


page1.tkraise()




window.mainloop()


