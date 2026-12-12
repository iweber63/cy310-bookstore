import tkinter as tk
from decimal import Decimal

def show_checkout(root, cart, on_logout, on_browse): 
    label = tk.Label(root, text="Cart", bg="white")
    label.grid(column = 1, row = 0)

    listbox = tk.Listbox(root, height=max(1, len(cart)), width=40)
    listbox.grid(column=1, row=1)

    for item in cart:
        listbox.insert(tk.END, f"{item[0]} - {item[4]}")


    price = tk.Text(root, height=1, width=15)
    price.grid(column=1, row=2)

    total = Decimal("0.00")

    for item in cart:
        book_price = Decimal(item[4].replace("$", ""))
        total += book_price

    price.insert("1.0", f"Price: ${total:.2f}")
    price.configure(state="disabled")

    browse = tk.Button(root, text="Browse Books", command=on_browse)
    browse.grid(column = 0, row = 12, padx= 10, pady=10)
    logout = tk.Button(root, text="Logout", command=on_logout)
    logout.grid(column = 2, row = 12, padx= 10, pady=10)

    def add_placeholder(widget, prompt):
        widget.insert("1.0", prompt)
        widget.config(fg="gray")

        def on_key(event):
            if widget.get("1.0", "end-1c") == prompt:
                widget.delete("1.0", tk.END)
                widget.config(fg="black")

        widget.bind("<KeyPress>", on_key)
                    
    text_box = tk.Text(root, height=1, width=30)
    text_box.grid(row=7, column=1)
    add_placeholder(text_box, "Enter card number")

    expire = tk.Text(root, height=1, width=15)
    expire.grid(row=8, column=1)
    add_placeholder(expire, "Expiration date")

    code = tk.Text(root, height=1, width=15)
    code.grid(row=9, column=1)
    add_placeholder(code, "Security code")
    #This exists soley to create space between buttons
    filler = tk.Label(root, text="", bg="white")
    filler.grid(column = 1, row = 10)
    filler1 = tk.Label(root, text="", bg="white")
    filler1.grid(column = 1, row = 3)

