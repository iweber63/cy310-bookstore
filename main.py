import tkinter as tk
from Frontend.login import show_login
from Frontend.cart import show_cart
from Frontend.checkout import show_checkout
from Frontend.browse import BookStoreApp, TEMP_BOOKS

#clear screen function
def clear_screen(root):
    for widget in root.winfo_children():
        widget.destroy()

def main():
    root = tk.Tk()

    #Config
    root.title("Bookstore Application")
    root.geometry("600x400")
    root.configure(bg='white')

    #Screen navigation
    cart = []
    def open_login():
        clear_screen(root)
        show_login(root, open_browse)

    def open_cart():
        clear_screen(root)
        show_cart(root, cart, open_login, open_checkout, open_browse)

    def open_checkout():
        clear_screen(root)
        show_checkout(root, cart, open_login, open_browse)


    def open_browse():
        clear_screen(root)
        BookStoreApp(root, TEMP_BOOKS, cart, open_login, open_cart)

    #Run GUI
    open_login()
    root.mainloop()

if __name__ == "__main__":
    main()