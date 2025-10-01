import tkinter
from tkinter import messagebox

# === Data Storage ===
users = {}  # Store users as {username: password}

# === Main Window ===
window = tkinter.Tk()
window.title("Login & Registration")
window.geometry('340x500')
window.configure(bg='#333333')

# === Container Frame ===
container = tkinter.Frame(window, bg='#333333')
container.pack(fill="both", expand=True)

# === Two Pages ===
login_frame = tkinter.Frame(container, bg="#640202")
register_frame = tkinter.Frame(container, bg="#AD3F3F")

for frame in (login_frame, register_frame):
    frame.place(x=0, y=0, width=340, height=500)

# === Functions ===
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
        login_frame.tkraise()

# === Login Widgets ===
login_label = tkinter.Label(login_frame, text="Login", bg='#333333', fg="#FF3399", font=("Arial", 24))
login_username_label = tkinter.Label(login_frame, text="Username", bg='#333333', fg="#FFFFFF", font=("Arial", 14))
login_username_entry = tkinter.Entry(login_frame, font=("Arial", 14))
login_password_label = tkinter.Label(login_frame, text="Password", bg='#333333', fg="#FFFFFF", font=("Arial", 14))
login_password_entry = tkinter.Entry(login_frame, show="*", font=("Arial", 14))
login_button = tkinter.Button(login_frame, text="Login", bg="#FF3399", fg="#FFFFFF", font=("Arial", 14), command=login)
go_to_register = tkinter.Button(login_frame, text="No account? Register", bg="#333333", fg="#FF3399", font=("Arial", 12), bd=0, command=register_frame.tkraise)

login_label.pack(pady=20)
login_username_label.pack()
login_username_entry.pack()
login_password_label.pack()
login_password_entry.pack()
login_button.pack(pady=10)
go_to_register.pack(pady=10)

# === Register Widgets ===
register_label = tkinter.Label(register_frame, text="Register", bg='#333333', fg="#FF3399", font=("Arial", 24))
reg_username_label = tkinter.Label(register_frame, text="New Username", bg='#333333', fg="#FFFFFF", font=("Arial", 14))
reg_username_entry = tkinter.Entry(register_frame, font=("Arial", 14))
reg_password_label = tkinter.Label(register_frame, text="New Password", bg='#333333', fg="#FFFFFF", font=("Arial", 14))
reg_password_entry = tkinter.Entry(register_frame, show="*", font=("Arial", 14))
register_button = tkinter.Button(register_frame, text="Register", bg="#FF3399", fg="#FFFFFF", font=("Arial", 14), command=register)
go_to_login = tkinter.Button(register_frame, text="Already have an account? Login", bg="#333333", fg="#FF3399", font=("Arial", 12), bd=0, command=login_frame.tkraise)

register_label.pack(pady=20)
reg_username_label.pack()
reg_username_entry.pack()
reg_password_label.pack()
reg_password_entry.pack()
register_button.pack(pady=10)
go_to_login.pack(pady=10)

# === Start with Login Page ===
login_frame.tkraise()

window.mainloop()
