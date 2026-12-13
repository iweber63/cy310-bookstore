
import tkinter as tk

from Frontend.login import show_login
from Frontend.browse import BookStoreApp
from Frontend.cart import show_cart
from Frontend.checkout import show_checkout


def clear_screen(root):
    for widget in root.winfo_children():
        widget.destroy()


def main():
    root = tk.Tk()

    root.title("Bookstore Application")
    root.geometry("600x400")
    root.configure(bg="white")

    cart = []
    current_user = None

    def open_login():
        nonlocal current_user

        clear_screen(root)
        cart.clear()
        current_user = None

        show_login(root, handle_login)

    def handle_login(account):
        nonlocal current_user

        current_user = account
        open_browse()

    def open_browse():
        clear_screen(root)

        BookStoreApp(
            root,
            cart,
            current_user,
            open_login,
            open_cart
        )

    def open_cart():
        clear_screen(root)

        show_cart(
            root,
            cart,
            open_login,
            open_checkout,
            open_browse
        )

    def open_checkout():
        clear_screen(root)

        show_checkout(
            root,
            cart,
            current_user,
            open_browse,
            open_login
        )

    open_login()

    root.mainloop()


if __name__ == "__main__":
    main()
