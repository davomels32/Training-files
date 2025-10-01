import tkinter as tk
from tkinter import messagebox

windows = tk.Tk()
windows.title("Tiwi's bank")
windows.geometry("500x700")
windows.config(bg="#555665")

login = tk.Frame (windows, bg="#555665")
reg = tk.Frame(windows,bg="#555665" )

for frame in (login, reg):
    frame.place(x=0, y=0, width= 500, height= 700)


login_frame = tk.Label(login, text="Login", bg="#555665", fg="#EF0B0B", font=("Arial", 40))






login_frame.pack()






login.tkraise()












windows.mainloop()