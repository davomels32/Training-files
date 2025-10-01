import tkinter as tk
from tkinter import messagebox

class LibraryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Library Management System - Login")
        self.root.geometry("400x300")
        
        # Login Screen
        self.username_label = tk.Label(root, text="Username:")
        self.username_label.pack(pady=10)
        self.username_entry = tk.Entry(root)
        self.username_entry.pack()
        
        self.password_label = tk.Label(root, text="Password:")
        self.password_label.pack(pady=10)
        self.password_entry = tk.Entry(root, show="*")
        self.password_entry.pack()
        
        self.login_button = tk.Button(root, text="Login", command=self.check_credentials)
        self.login_button.pack(pady=20)
        
        self.role = None  # Keeps track of the role of the logged-in user

    def check_credentials(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        # Dummy credentials for testing
        if username == "admin" and password == "admin123":
            self.role = "Admin"
            self.open_admin_interface()
        elif username == "user" and password == "user123":
            self.role = "User"
            self.open_user_interface()
        else:
            messagebox.showerror("Error", "Invalid credentials")

    def open_user_interface(self):
        # Destroy login widgets
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # User Interface
        self.root.title("Library Management System - User")
        
        self.search_button = tk.Button(self.root, text="Search Books", command=self.search_books)
        self.search_button.pack(pady=10)
        
        self.borrow_button = tk.Button(self.root, text="Borrow Book", command=self.borrow_book)
        self.borrow_button.pack(pady=10)
        
        self.return_button = tk.Button(self.root, text="Return Book", command=self.return_book)
        self.return_button.pack(pady=10)
        
        self.recommend_button = tk.Button(self.root, text="Recommendations", command=self.show_recommendations)
        self.recommend_button.pack(pady=10)
    
    def open_admin_interface(self):
        # Destroy login widgets
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Admin Interface
        self.root.title("Library Management System - Admin")
        
        self.add_book_button = tk.Button(self.root, text="Add Book", command=self.add_book)
        self.add_book_button.pack(pady=10)
        
        self.update_book_button = tk.Button(self.root, text="Update Book", command=self.update_book)
        self.update_book_button.pack(pady=10)
        
        self.remove_book_button = tk.Button(self.root, text="Remove Book", command=self.remove_book)
        self.remove_book_button.pack(pady=10)
        
        self.popular_books_button = tk.Button(self.root, text="View Popular Books", command=self.view_popular_books)
        self.popular_books_button.pack(pady=10)
        
        self.manage_fines_button = tk.Button(self.root, text="Manage Fines", command=self.manage_fines)
        self.manage_fines_button.pack(pady=10)

    # Example User Methods
    def search_books(self):
        messagebox.showinfo("Search Books", "Search functionality here.")
        
    def borrow_book(self):
        messagebox.showinfo("Borrow Book", "Borrow functionality here.")
        
    def return_book(self):
        messagebox.showinfo("Return Book", "Return functionality here.")
        
    def show_recommendations(self):
        messagebox.showinfo("Recommendations", "Recommendations functionality here.")
    
    # Example Admin Methods
    def add_book(self):
        messagebox.showinfo("Add Book", "Add Book functionality here.")
        
    def update_book(self):
        messagebox.showinfo("Update Book", "Update Book functionality here.")
        
    def remove_book(self):
        messagebox.showinfo("Remove Book", "Remove functionality here.")
        
    def view_popular_books(self):
        messagebox.showinfo("Popular Books", "Popular Books functionality here.")
        
    def manage_fines(self):
        messagebox.showinfo("Manage Fines", "Manage Fines functionality here.")
    

# Main Program
root = tk.Tk()
app = LibraryApp(root)
root.mainloop()
