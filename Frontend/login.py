import tkinter as tk

def show_login(root, on_browse):

    filler = tk.Label(root, text="", bg="white")
    filler.grid(column = 1, row = 0)

    label = tk.Label(root, text="Login", bg="white")
    label.grid(column=1, row = 1)

    user_label = tk.Label(root, text="Username:", bg="white")
    user_label.grid(column=0, row=2, padx=15)

    user = tk.Entry(root, width=20)
    user.grid(column=1, row=2, padx=15)

    word_label = tk.Label(root, text="Password:", bg="white")
    word_label.grid(column=0, row=3, padx=15)

    word = tk.Entry(root, width=20, show='*')
    word.grid(column = 1,row=3, padx = 15)

    login = tk.Button(root, text="Login")
    login.grid(column = 1, row = 4)

    filler1 = tk.Label(root, text="", bg="white")
    filler1.grid(column = 1, row = 5)
    filler2 = tk.Label(root, text="Browse       books", bg="white", fg="white")
    filler2.grid(column = 2, row = 5, padx=10)

    browse = tk.Button(root, text="Browse Books", command=on_browse)
    browse.grid(column = 0, row = 6, padx= 10, pady=10)
