import tkinter as tk
from tkinter import ttk, messagebox

# Function to add items to the shopping cart
def add_to_cart():
    item = item_entry.get().strip()
    quantity = quantity_entry.get().strip()
    price = price_entry.get().strip()
    category = category_var.get()

    # Validate item name
    if not item:
        messagebox.showwarning(
            "Missing Information",
            "Please enter an item name."
        )
        return

    # Validate quantity
    try:
        quantity = int(quantity)
        if quantity <= 0:
            raise ValueError
    except ValueError:
        messagebox.showwarning(
            "Invalid Quantity",
            "Please enter a valid number."
        )
        return

    # Validate price
    try:
        price = float(price)
        if price < 0:
            raise ValueError
    except ValueError:
        messagebox.showwarning(
            "Invalid Price",
            "Please enter a valid price."
        )
        return

    # Calculate item total
    item_total = quantity * price

    # Add item details to shopping cart
    cart_listbox.insert(
        tk.END,
        f"{quantity} x {item} ({category}) - "
        f"${price:.2f} each - Total: ${item_total:.2f}"
    )

    # Clear input fields
    item_entry.delete(0, tk.END)
    quantity_entry.delete(0, tk.END)
    price_entry.delete(0, tk.END)
    item_entry.focus()

    update_total()

# Function to display application information
def about():
    messagebox.showinfo(
        "About Nosh & Nibbles",
        "Nosh & Nibbles Grocery Store\n"
        "first App\n"
    )

# Function to clear the shopping cart
def clear_cart():
    cart_listbox.delete(0, tk.END)
    update_total()

# Function to update the total number of items
def update_total():
    cart_entries = cart_listbox.get(0, tk.END)

    total_items = sum(
        int(entry.split(" x ")[0])
        for entry in cart_entries
    )

    order_total = sum(
        float(entry.split("Total: $")[1])
        for entry in cart_entries
    )

    total_label.config(text=f"Total Items: {total_items}")
    total_price_label.config(text=f"Order Total: ${order_total:.2f}")

    progress["value"] = min(total_items, 100)

# Create the main application window
root = tk.Tk()
root.title("Nosh & Nibbles - Grocery Store")
root.geometry("700x600")

# Create the application menu bar
menubar = tk.Menu(root)
root.config(menu=menubar)

# Create the File menu
file_menu = tk.Menu(menubar, tearoff=0)
file_menu.add_command(label="New Order", command=clear_cart)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)
menubar.add_cascade(label="File", menu=file_menu)

# Create the Help menu
help_menu = tk.Menu(menubar, tearoff=0)
help_menu.add_command(label="Application Info", command=about)
help_menu.add_command(
    label="Inventory Number: (619) 867-5309",
    command=lambda: messagebox.showinfo(
        "Inventory Number",
        "Nosh & Nibbles Inventory number\n(619) 867-5309"
    )
)

menubar.add_cascade(label="Help", menu=help_menu)

# Create the main frame
content = ttk.Frame(root, padding=(15, 15, 15, 15))
content.grid(column=0, row=0, sticky=(tk.W, tk.E, tk.N, tk.S))

root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

content.columnconfigure(0, weight=1)
content.columnconfigure(1, weight=1)
content.columnconfigure(2, weight=1)

# Application heading
title_label = ttk.Label(
    content,
    text="Welcome to Nosh & Nibbles",
    font=("Arial", 18, "bold")
)
title_label.grid(column=0, row=0, columnspan=3, pady=15)

# Item name input
item_label = ttk.Label(content, text="Enter Item:")
item_label.grid(column=0, row=1, padx=5, pady=5, sticky=tk.W)

item_entry = ttk.Entry(content, width=25)
item_entry.grid(column=1, row=1, padx=5, pady=5, sticky=(tk.W, tk.E))

# Quantity input
quantity_label = ttk.Label(content, text="Quantity:")
quantity_label.grid(column=0, row=2, padx=5, pady=5, sticky=tk.W)

quantity_entry = ttk.Entry(content, width=25)
quantity_entry.grid(column=1, row=2, padx=5, pady=5, sticky=(tk.W, tk.E))

# Price input
price_label = ttk.Label(content, text="Unit Price ($):")
price_label.grid(column=0, row=3, padx=5, pady=5, sticky=tk.W)

price_entry = ttk.Entry(content, width=25)
price_entry.grid(column=1, row=3, padx=5, pady=5, sticky=(tk.W, tk.E))

# Category selection
category_var = tk.StringVar(value="Fruits")

category_label = ttk.Label(content, text="Category:")
category_label.grid(column=0, row=4, padx=5, pady=5, sticky=tk.W)

ttk.Radiobutton(
    content, text="Fruits", variable=category_var, value="Fruits"
).grid(column=1, row=4, padx=5, pady=5, sticky=tk.W)

ttk.Radiobutton(
    content, text="Vegetables", variable=category_var, value="Vegetables"
).grid(column=1, row=5, padx=5, pady=5, sticky=tk.W)

ttk.Radiobutton(
    content, text="Dairy", variable=category_var, value="Dairy"
).grid(column=1, row=6, padx=5, pady=5, sticky=tk.W)

# Add to Cart button
add_button = ttk.Button(content, text="Add to Cart", command=add_to_cart)
add_button.grid(column=2, row=1, rowspan=2, padx=10, pady=5)

# Shopping cart display
cart_label = ttk.Label(content, text="Shopping Cart:")
cart_label.grid(column=0, row=7, padx=5, pady=10, sticky=tk.W)

cart_listbox = tk.Listbox(content, height=10)
cart_listbox.grid(
    column=0, row=8, columnspan=3, padx=5, pady=5, sticky=(tk.W, tk.E)
)

# Clear Cart button
clear_button = ttk.Button(content, text="Clear Cart", command=clear_cart)
clear_button.grid(column=2, row=9, padx=5, pady=5)

# Total item counter
total_label = ttk.Label(content, text="Total Items: 0")
total_price_label = ttk.Label(content, text="Order Total: $0.00")
total_price_label.grid(column=1, row=11, padx=5, pady=5, sticky=tk.W)
total_label.grid(column=0, row=9, columnspan=2, padx=5, pady=5, sticky=tk.W)

# Progress bar
progress = ttk.Progressbar(
    content,
    orient="horizontal",
    length=200,
    mode="determinate",
    maximum=100
)
progress.grid(column=0, row=10, columnspan=3, padx=5, pady=10, sticky=tk.W)

# Start the Tkinter application
root.mainloop()
