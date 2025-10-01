import tkinter
from tkinter import *
def hello():
        print("hello world")


if __name__ =="__main__":
    window = tkinter.Tk()
    window.title("CLASS GUI")
    window.geometry("1024x400")
    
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

    window.mainloop()
