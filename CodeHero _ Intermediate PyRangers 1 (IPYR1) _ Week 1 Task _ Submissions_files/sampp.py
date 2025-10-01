import tkinter
from tkinter import messagebox
users= []
def login():
    username = login_username_entry.get().strip()
    password = login_password_entry.get().strip()

    if username in users and users[username] == password:
        messagebox.showinfo("Login Success", f"Welcome {username}!")
    else:
        messagebox.showerror("Error", "Invalid login credentials.")

def register():
    username = reg_username_entry.get().strip()
    password = reg_password_entry.get().strip()

    if username == "" or password == "":
        messagebox.showerror("Error", "Please fill in all fields.")
    elif username in users:
        messagebox.showerror("Error", "Username already exists.")
    else:
        users[username] = password
        messagebox.showinfo("Success", "Registration successful!")
        loginframe.tkraise()


root = tkinter.Tk()
root.title("Login and Reg Page")
root.geometry('300x500')
root.configure(bg= '#323332')

con = tkinter.Frame(root, bg='#323332')
con.pack(fill="both", expand=True)

loginframe = tkinter.Frame(con, bg="#499049")
regframe = tkinter.Frame(con, bg="#A12816") 
for frame in (loginframe, regframe):
    frame.place(x=0, y=0, width=300, height=500)


login_label = tkinter.Label(loginframe, text="Login", bg="#499049", fg="#FBF7F9", font=("Arial", 50))
login_username_label = tkinter.Label(loginframe, text="Username", bg="#499049", fg="#FFFFFF", font=("Arial", 14))
login_username_entry = tkinter.Entry(loginframe, font=("Arial", 14))
login_password_label = tkinter.Label(loginframe, text="Password", bg="#499049", fg="#FFFFFF", font=("Arial", 14))
login_password_entry = tkinter.Entry(loginframe, show="*", font=("Arial", 14))
login_button = tkinter.Button(loginframe, text="Login", bg="#FF3399", fg="#FFFFFF", font=("Arial", 14), command=login)
go_to_register = tkinter.Button(loginframe, text="No account? Register", bg="#DEA6A6", fg="#0B0B0B", font=("Arial", 12), bd=0, command=regframe.tkraise)

login_label.pack(pady=20)
login_username_label.pack()
login_username_entry.pack()
login_password_label.pack()
login_password_entry.pack()
login_button.pack(pady=10)
go_to_register.pack(pady=10)

register_label = tkinter.Label(regframe, text="Register", bg='#333333', fg="#FF3399", font=("Arial", 24))
reg_username_label = tkinter.Label(regframe, text="New Username", bg='#333333', fg="#FFFFFF", font=("Arial", 14))
reg_username_entry = tkinter.Entry(regframe, font=("Arial", 14))
reg_password_label = tkinter.Label(regframe, text="New Password", bg='#333333', fg="#FFFFFF", font=("Arial", 14))
reg_password_entry = tkinter.Entry(regframe, show="*", font=("Arial", 14))
register_button = tkinter.Button(regframe, text="Register", bg="#FF3399", fg="#FFFFFF", font=("Arial", 14), command=register)
go_to_login = tkinter.Button(regframe, text="Already have an account? Login", bg="#333333", fg="#FF3399", font=("Arial", 12), bd=0, command=loginframe.tkraise)

register_label.pack(pady=20)
reg_username_label.pack()
reg_username_entry.pack()
reg_password_label.pack()
reg_password_entry.pack()
register_button.pack(pady=10)
go_to_login.pack(pady=10)







loginframe.tkraise()

root.mainloop()