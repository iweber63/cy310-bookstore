import tkinter as tk
from tkinter import messagebox


def show_cart(root, cart, on_logout, on_checkout, on_browse):

    root.configure(bg="white")

    label = tk.Label(
        root,
        text="Double click to remove from cart.",
        bg="white"
    )
    label.grid(column=1, row=0, pady=10)

    listbox = tk.Listbox(
        root,
        height=max(1, len(cart)),
        width=40
    )
    listbox.grid(column=1, row=1, padx=10, pady=10)

    # Populate cart with book titles and prices
    for item in cart:
        listbox.insert(
            tk.END,
            f"{item[0]} - ${item[4]}"
        )

    # Remove selected book from cart
    def remove(event):
        box = event.widget
        index = box.nearest(event.y)

        row = box.bbox(index)

        # Ensure the user actually clicked a list item
        if row is None or not (
            row[1] <= event.y < row[1] + row[3]
        ):
            return

        removed_book = cart.pop(index)
        box.delete(index)

        messagebox.showinfo(
            "Cart Updated",
            f"{removed_book[0]} was removed from your cart."
        )

    listbox.bind("<Double-1>", remove)

    # Checkout button
    button = tk.Button(
        root,
        text="Checkout",
        width=15,
        command=on_checkout
    )
    button.grid(column=1, row=6, pady=10)

    # Browse Books button
    browse = tk.Button(
        root,
        text="Browse Books",
        command=on_browse
    )
    browse.grid(
        column=0,
        row=8,
        padx=10,
        pady=10
    )

    # Logout button
    logout = tk.Button(
        root,
        text="Logout",
        command=on_logout
    )
    logout.grid(
        column=2,
        row=8,
        padx=10,
        pady=10
    )
