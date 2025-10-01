import tkinter as tk
from tkinter import ttk


#winndows
window = tk.Tk()
window.title("GUI INTERFACE")
window.geometry('300x300')

title_label = ttk.Label(master=window, text='Miles to Kilometers', background="#ffffff")
title_label.pack()


input_frame = ttk.Frame(master=window)
entry = ttk.Entry(master= input_frame)
button = ttk.Button(master=input_frame, text='Convert')
entry.pack(side= 'left')
button.pack(side= 'left')
input_frame.pack(pady = 10)

output_label =ttk.Label (master=window, text='output', font="Calibri 24 bold")
output_label.pack(pady= 5)






window.mainloop()

