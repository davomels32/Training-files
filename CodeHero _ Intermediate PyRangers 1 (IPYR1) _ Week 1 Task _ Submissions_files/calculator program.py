from tkinter import *

window = Tk()
window.title("Calculator")

def button_click(num):
    window.delete(0, END)
    window.insert(0, num)



w = Entry(window, width=45, borderwidth=7)
w.insert(2, "Enter a number")
w.grid (row=0, column=0, columnspan=3, padx= 30, pady= 10)
button_1 = Button(window, text= "1", padx=50, pady=30, command=lambda: button_click(1))
button_2 = Button(window, text= "2", padx=50, pady=30, command=button_click)
button_3 = Button(window, text= "3", padx=50, pady=30, command=button_click)
button_4 = Button(window, text= "4", padx=50, pady=30, command=button_click)
button_5 = Button(window, text= "5", padx=50, pady=30, command=button_click)
button_6 = Button(window, text= "6", padx=50, pady=30, command=button_click)
button_7 = Button(window, text= "7", padx=50, pady=30, command=button_click)
button_8 = Button(window, text= "8", padx=50, pady=30, command=button_click)
button_9 = Button(window, text= "9", padx=50, pady=30, command=button_click)
button_0 = Button(window, text= "0", padx=50, pady=30, command=button_click)

button_add = Button(window, text= "+", padx=50, pady=30, command=button_click)
button_equ = Button(window, text= "=", padx=105, pady=30, command=button_click)
button_clear = Button(window, text= "Clear", padx=95, pady=30, command=button_click)
#Put buttons on the screen
button_1.grid(row=3, column=0)
button_2.grid(row=3, column=1)
button_3.grid(row=3, column=2)

button_4.grid(row=2, column=0)
button_5.grid(row=2, column=1)
button_6.grid(row=2, column=2)

button_7.grid(row=1, column=0)
button_8.grid(row=1, column=1)
button_9.grid(row=1, column=2)

button_0.grid(row=4, column=0)


button_add.grid (row= 5, column= 0)
button_equ.grid(row=5, column=1, columnspan=2)
button_clear.grid(row=4, column=1, columnspan= 2)



















window.mainloop()