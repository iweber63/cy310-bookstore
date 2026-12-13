
import tkinter as tk
from tkinter import messagebox

from Backend.authentication import AuthenticationUnavailable, authenticate_user


def show_login(root, on_login):

    root.configure(bg="white")

    tk.Label(
        root, text="Login", bg="white"
    ).grid(row=1, column=1, pady=10)

    tk.Label(
        root, text="Username:", bg="white"
    ).grid(row=2, column=0, padx=15)

    user = tk.Entry(root, width=20)
    user.grid(row=2, column=1, padx=15)

    tk.Label(
        root, text="Password:", bg="white"
    ).grid(row=3, column=0, padx=15)

    word = tk.Entry(root, width=20, show="*")
    word.grid(row=3, column=1, padx=15)

    def login():
        username = user.get().strip()
        password = word.get()
        word.delete(0, tk.END)

        if not username or not password:
            messagebox.showwarning(
                "Missing Information",
                "Enter your username and password."
            )
            return

        try:
            account = authenticate_user(username, password, report_database_errors=True)
        except AuthenticationUnavailable:
            messagebox.showerror(
                "Login Unavailable",
                "Could not connect to the account database. Try again when it is available."
            )
            return

        if account:
            on_login(account)
        else:
            messagebox.showerror(
                "Login Failed",
                "Invalid username or password."
            )

    tk.Button(
        root,
        text="Login",
        command=login,
        width=15
    ).grid(row=4, column=1, pady=15)

    word.bind("<Return>", lambda event: login())
