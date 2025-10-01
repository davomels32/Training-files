import tkinter
from tkinter import ttk

window = tkinter.Tk()  # must go first
window.title("Data Entry Form")
frame = tkinter.Frame(window, padx=10, pady=10) #used to create widget and define
frame.pack() #is used to organise the widget on the screen

user_infor_frame = tkinter.LabelFrame(frame, text = "user Information")
user_infor_frame.grid(row =0, column=0, padx=30, pady=30)

first_name_label = tkinter.Label(user_infor_frame, text ="First Name")
first_name_label.grid(row=0, column=0)
last_name_label = tkinter.Label(user_infor_frame, text ="Last Name")
last_name_label.grid(row=0, column=1)

first_name_entry= tkinter.Entry(user_infor_frame)
last_name_entry= tkinter.Entry(user_infor_frame)
first_name_entry.grid(row=1, column=0)
last_name_entry.grid(row=1, column=1)

title = tkinter.Label(user_infor_frame, text="Title")
title_box = ttk.Combobox(user_infor_frame, values = ["select one", "Mr.", "Miss.", "Mrs.", "Dr."])
title.grid(row=0, column=2)
title_box.grid(row=1, column=2)

age_label =tkinter.Label(user_infor_frame, text="Age")
age_spinbox = tkinter.Spinbox(user_infor_frame, from_=15, to=90)
age_label.grid(row=2, column=0)
age_spinbox.grid(row=3, column=0)

nationality_label = tkinter.Label(user_infor_frame, text= "Nationality")
nationality_combobox = ttk.Combobox(user_infor_frame, values=["Afghanistan", "Albania", "Algeria", "Andorra", "Angola", "Antigua and Barbuda", "Argentina", "Armenia", "Australia", "Austria", "Azerbaijan", "Bahamas", "Bahrain", "Bangladesh", "Barbados", "Belarus", "Belgium", "Belize", "Benin", "Bhutan", "Bolivia", "Bosnia and Herzegovina", "Botswana", "Brazil", "Brunei", "Bulgaria", "Burkina Faso", "Burundi", "Cabo Verde", "Cambodia", "Cameroon", "Canada", "Central African Republic", "Chad", "Chile", "China", "Colombia", "Comoros", "Congo, Democratic Republic of the", "Congo, Republic of the", "Costa Rica", "Croatia", "Cuba", "Cyprus", "Czech Republic", "Denmark", "Djibouti", "Dominica", "Dominican Republic", "East Timor (Timor-Leste)", "Ecuador", "Egypt", "El Salvador", "Equatorial Guinea", "Eritrea", "Estonia", "Eswatini", "Ethiopia", "Fiji", "Finland", "France", "Gabon", "Gambia", "Georgia", "Germany", "Ghana", "Greece", "Grenada", "Guatemala", "Guinea", "Guinea-Bissau", "Guyana", "Haiti", "Honduras", "Hungary", "Iceland", "India", "Indonesia", "Iran", "Iraq", "Ireland", "Israel", "Italy", "Jamaica", "Japan", "Jordan", "Kazakhstan", "Kenya", "Kiribati", "Korea, North",
])
nationality_label.grid (row = 2 , column=1)
nationality_combobox.grid(row=3, column=1)



for widget in user_infor_frame.winfo_children():
    widget.grid_configure(padx = 10, pady=5)

#saving course info
courses_frame = tkinter.LabelFrame(frame, text = "user Information")
courses_frame.grid(row =1, column=0, sticky="news", padx=30, pady=30)

registered_label = tkinter.Label(courses_frame, text = "Registration Status")





window.mainloop() #runs and infinite loop as long as the program is executed
print ("my name is rianne")
