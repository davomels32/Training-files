import tkinter
from tkinter import *


def dave():
    pass


window= tkinter.Tk()
window.title("CodeHero")
window.geometry("300x400") #adding the default screen size


class2 = Menu(window)
window.config(menu = class2)

#Menu creation
my_file_menu = Menu(class2)
class2.add_cascade(label= "File", menu = my_file_menu)
my_file_menu.add_command(label= "New", command = dave)
my_file_menu.add_separator()
my_file_menu.add_command(label= "Exit", command = window.quit)

my_edit_menu = Menu(class2)
class2.add_cascade(label= "Edit", menu = my_edit_menu)
my_edit_menu.add_command(label= "Undo", command = dave)
my_edit_menu.add_command(label= "Redo", command = window.quit)






window.mainloop()
