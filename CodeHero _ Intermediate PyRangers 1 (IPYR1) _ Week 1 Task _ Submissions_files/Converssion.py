import tkinter as tk
from tkinter import ttk

# === Conversion Function ===
def convert():
    try:
        miles = float(entry.get())
        km = round(miles * 1.60934, 2)
        output_label.config(text=f"{km} km")
    except ValueError:
        output_label.config(text="Invalid input")

# === Window ===
window = tk.Tk()
window.title("GUI INTERFACE")
window.geometry('300x300')
window.configure(bg="#ffffff")

# === Title ===
title_label = ttk.Label(master=window, text='Miles to Kilometers', background="#ffffff", font="Calibri 16")
title_label.pack(pady=10)
title_label2 = ttk.Label(master=window, text='Metres to Kilometre', background="#ffffff", font="Calibri 16")
title_label2.pack(pady=10)

# === Input Frame ===
input_frame = ttk.Frame(master=window)
entry = ttk.Entry(master=input_frame)
button = ttk.Button(master=input_frame, text='Convert', command=convert)
entry.pack(side='left', padx=5)
button.pack(side='left')
input_frame.pack(pady=10)

# === Output Label ===
output_label = ttk.Label(master=window, text='0 km', font="Calibri 24 bold", background="#ffffff")
output_label.pack(pady=10)

# === Run App ===
window.mainloop()
