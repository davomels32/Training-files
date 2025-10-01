import tkinter
from cProfile import label
from tkinter import *


def geo ():
    print ("List all the boys in class today")
    

if __name__ == "__main__": #entry point or main function of my program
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




    def hello ():
        print(textentry.get())
    
    apple = tkinter.Label(window, text="Darren")
    button = tkinter.Button (window, text= "Graphics", command=hello)
    button2 = tkinter.Button(window, text="George", command= hello )
   # apple.pack()
    #button.pack()
    
    textentry = tkinter.Entry(window, width= 50, show="*")
    #textentry.pack()
    #button2.pack()


    def countprice():
        total =int(price_entry.get()) * int (number_entry.get())
        total_entry.insert(0, string=str(total))
    
    price = tkinter.Label(window, text="Price of the item")
    price_entry = tkinter.Entry(window)
    number= tkinter.Label(window, text="Number of Items")
    number_entry = tkinter.Entry(window)
    total= tkinter.Label(window, text="Total Price")
    total_entry = tkinter.Entry(window)
    calculatebutton = tkinter.Button(window, text="calculate Total", command=countprice)
    price.pack()
    price_entry.pack()
    number.pack()
    number_entry.pack()
    total.pack() #side= "left"
    total_entry.pack() #side= "right"
    calculatebutton.pack() #fill "x"
    '''
    price = tkinter.Label(window, text="Price of the item")
    price_entry = tkinter.Entry(window)
    number= tkinter.Label(window, text="Number of Items")
    number_entry = tkinter.Entry(window)
    total= tkinter.Label(window, text="Total Price")
    total_entry = tkinter.Entry(window)
    calculatebutton = tkinter.Button(window, text="calculate Total", command=countprice)
    price.place(x= 10, y=10)
    price_entry(x= 20, y=10)
'''

    
    window.mainloop()


