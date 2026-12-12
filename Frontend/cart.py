import tkinter as tk

def show_cart(root, cart, on_logout, on_checkout):

    label = tk.Label(root, text="Double click to remove from cart.", bg="white")
    label.grid(column = 1, row = 0)

    listbox = tk.Listbox(root,height=max(1, len(cart)))
    listbox.grid(column = 1, row = 1)

    for item in cart:
        listbox.insert(tk.END, item)


    def remove(event):
        box = event.widget
        index = listbox.nearest(event.y)

        row = box.bbox(index)
        if row is None or not (row[1] <= event.y < row[1] + row[3]):
            return

        cart.pop(index)
        box.delete(index)


    listbox.bind("<Double-1>", remove)




    button = tk.Button(root, text="Checkout", width=15, command=on_checkout)
    button.grid(column = 1, row = 6)

    #This exists soley to create space between buttons
    label = tk.Label(root, text="", bg="white")
    label.grid(column = 1, row = 7)

    browse = tk.Button(root, text="Browse Books")
    browse.grid(column = 0, row = 8, padx= 10, pady=10)
    logout = tk.Button(root, text="Logout", command=on_logout)
    logout.grid(column = 2, row = 8, padx= 10, pady=10)
