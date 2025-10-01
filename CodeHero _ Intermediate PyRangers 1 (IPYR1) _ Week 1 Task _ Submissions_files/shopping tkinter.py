import tkinter
from tkinter import messagebox

# === Data Storage ===
inventory_list = []
inventory_dict = {}

# === Main Window ===
window = tkinter.Tk()
window.title("Inventory Manager")
window.geometry("400x500")
window.configure(bg="#333333")

# === Functions ===
def add_item():
    name = name_entry.get().strip()
    quantity = quantity_entry.get().strip()
    price = price_entry.get().strip()

    if not name or not quantity or not price:
        messagebox.showerror("Error", "All fields are required.")
        return

    try:
        quantity = int(quantity)
        price = float(price)
    except ValueError:
        messagebox.showerror("Error", "Quantity must be an integer and Price must be a number.")
        return

    if name in inventory_dict:
        messagebox.showerror("Error", "Item already exists.")
        return

    item = {"Name": name, "Quantity": quantity, "Price": price}
    inventory_list.append(item)
    inventory_dict[name] = item
    messagebox.showinfo("Success", f"Item '{name}' added.")
    clear_entries()

def clear_entries():
    name_entry.delete(0, tkinter.END)
    quantity_entry.delete(0, tkinter.END)
    price_entry.delete(0, tkinter.END)

def search_item():
    keyword = search_entry.get().strip().lower()
    matches = []
    for item in inventory_list:
        if keyword in item["Name"].lower():
            matches.append(f"{item['Name']} - Qty: {item['Quantity']}, Price: ${item['Price']:.2f}")
    if matches:
        messagebox.showinfo("Search Results", "\n".join(matches))
    else:
        messagebox.showinfo("Search Results", "No items found.")

def sort_items():
    inventory_list.sort(key=lambda x: x["Name"].lower())
    messagebox.showinfo("Sorted", "Inventory sorted by item name.")

# === Widgets ===
title_label = tkinter.Label(window, text="Inventory Manager", bg="#333333", fg="#FF3399", font=("Arial", 20))
title_label.pack(pady=10)

# Input fields
name_label = tkinter.Label(window, text="Item Name:", bg="#333333", fg="#FFFFFF", font=("Arial", 12))
name_label.pack(pady=2)
name_entry = tkinter.Entry(window, font=("Arial", 12))
name_entry.pack(pady=2)

quantity_label = tkinter.Label(window, text="Quantity:", bg="#333333", fg="#FFFFFF", font=("Arial", 12))
quantity_label.pack(pady=2)
quantity_entry = tkinter.Entry(window, font=("Arial", 12))
quantity_entry.pack(pady=2)

price_label = tkinter.Label(window, text="Price:", bg="#333333", fg="#FFFFFF", font=("Arial", 12))
price_label.pack(pady=2)
price_entry = tkinter.Entry(window, font=("Arial", 12))
price_entry.pack(pady=2)

add_button = tkinter.Button(window, text="Add Item", bg="#FF3399", fg="#FFFFFF", font=("Arial", 12), command=add_item)
add_button.pack(pady=10)

# Search section
search_label = tkinter.Label(window, text="Search by Name:", bg="#333333", fg="#FFFFFF", font=("Arial", 12))
search_label.pack(pady=5)
search_entry = tkinter.Entry(window, font=("Arial", 12))
search_entry.pack(pady=2)

search_button = tkinter.Button(window, text="Search", bg="#666666", fg="#FFFFFF", font=("Arial", 12), command=search_item)
search_button.pack(pady=5)

sort_button = tkinter.Button(window, text="Sort by Name", bg="#666666", fg="#FFFFFF", font=("Arial", 12), command=sort_items)
sort_button.pack(pady=5)

window.mainloop()
