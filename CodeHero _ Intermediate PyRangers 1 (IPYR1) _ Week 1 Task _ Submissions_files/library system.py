import tkinter as tk
from tkinter import messagebox
import csv

# Book Class
class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_available = True

# User Class
class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
        self.borrowed_books = []

# Library Class
class Library:
    def __init__(self):
        self.books = []
        self.users = []
        self.transactions = []
        self.load_data()

    def add_book(self, title, author, isbn):
        for book in self.books:
            if book.isbn == isbn:
                return "Book with this ISBN already exists."
        new_book = Book(title, author, isbn)
        self.books.append(new_book)
        self.save_books()
        return f"Book '{title}' added successfully!"

    def borrow_book(self, user_id, isbn):
        user = self.find_user(user_id)
        book = self.find_book(isbn)
        if user and book and book.is_available:
            book.is_available = False
            user.borrowed_books.append(book)
            self.transactions.append((user_id, isbn, "Borrowed"))
            self.save_books()
            return f"Book '{book.title}' borrowed successfully!"
        elif not book:
            return "Book not found."
        elif not book.is_available:
            return "Book is already borrowed."
        elif not user:
            return "User not found."

    def return_book(self, user_id, isbn):
        user = self.find_user(user_id)
        book = self.find_book(isbn)
        if user and book and book in user.borrowed_books:
            book.is_available = True
            user.borrowed_books.remove(book)
            self.transactions.append((user_id, isbn, "Returned"))
            self.save_books()
            return f"Book '{book.title}' returned successfully!"
        elif not book:
            return "Book not found."
        elif not user:
            return "User not found."
        else:
            return "This user has not borrowed this book."

    def add_user(self, user_id, name):
        for user in self.users:
            if user.user_id == user_id:
                return "User ID already exists."
        new_user = User(user_id, name)
        self.users.append(new_user)
        self.save_users()
        return f"User '{name}' added successfully!"

    def find_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                return book
        return None

    def find_user(self, user_id):
        for user in self.users:
            if user.user_id == user_id:
                return user
        return None

    def save_books(self):
        with open("books.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Title", "Author", "ISBN", "Available"])
            for book in self.books:
                writer.writerow([book.title, book.author, book.isbn, book.is_available])

    def save_users(self):
        with open("users.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["User ID", "Name"])
            for user in self.users:
                writer.writerow([user.user_id, user.name])

    def load_data(self):
        # Load books
        try:
            with open("books.csv", "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    book = Book(row["Title"], row["Author"], row["ISBN"])
                    book.is_available = row["Available"] == "True"
                    self.books.append(book)
        except FileNotFoundError:
            pass

        # Load users
        try:
            with open("users.csv", "r") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    user = User(row["User ID"], row["Name"])
                    self.users.append(user)
        except FileNotFoundError:
            pass

# GUI Class
class LibraryApp:
    def __init__(self, root, library):
        self.library = library
        self.root = root
        self.root.title("Library Management System")
        self.root.geometry("400x400")

        # Labels and Entries
        self.user_id_label = tk.Label(root, text="User ID:")
        self.user_id_label.pack()
        self.user_id_entry = tk.Entry(root)
        self.user_id_entry.pack()

        self.name_label = tk.Label(root, text="Name:")
        self.name_label.pack()
        self.name_entry = tk.Entry(root)
        self.name_entry.pack()

        self.title_label = tk.Label(root, text="Book Title:")
        self.title_label.pack()
        self.title_entry = tk.Entry(root)
        self.title_entry.pack()

        self.author_label = tk.Label(root, text="Author:")
        self.author_label.pack()
        self.author_entry = tk.Entry(root)
        self.author_entry.pack()

        self.isbn_label = tk.Label(root, text="ISBN:")
        self.isbn_label.pack()
        self.isbn_entry = tk.Entry(root)
        self.isbn_entry.pack()

        # Buttons
        self.add_user_button = tk.Button(root, text="Add User", command=self.add_user)
        self.add_user_button.pack()

        self.add_book_button = tk.Button(root, text="Add Book", command=self.add_book)
        self.add_book_button.pack()

        self.borrow_button = tk.Button(root, text="Borrow Book", command=self.borrow_book)
        self.borrow_button.pack()

        self.return_button = tk.Button(root, text="Return Book", command=self.return_book)
        self.return_button.pack()

    # Button functions
    def add_user(self):
        user_id = self.user_id_entry.get()
        name = self.name_entry.get()
        result = self.library.add_user(user_id, name)
        messagebox.showinfo("Add User", result)

    def add_book(self):
        title = self.title_entry.get()
        author = self.author_entry.get()
        isbn = self.isbn_entry.get()
        result = self.library.add_book(title, author, isbn)
        messagebox.showinfo("Add Book", result)

    def borrow_book(self):
        user_id = self.user_id_entry.get()
        isbn = self.isbn_entry.get()
        result = self.library.borrow_book(user_id, isbn)
        messagebox.showinfo("Borrow Book", result)

    def return_book(self):
        user_id = self.user_id_entry.get()
        isbn = self.isbn_entry.get()
        result = self.library.return_book(user_id, isbn)
        messagebox.showinfo("Return Book", result)

# Main program
if __name__ == "__main__":
    library = Library()
    root = tk.Tk()
    app = LibraryApp(root, library)
    root.mainloop()
