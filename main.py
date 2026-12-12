import tkinter as tk
from Frontend.login import show_login
from Frontend.cart import show_cart
from Frontend.checkout import show_checkout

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

    #Screen navigation/cart setup
    cart = ["Book 1", "Book 2"]
    def open_login():
        clear_screen(root)
        show_login(root, open_cart)

    def open_cart():
        clear_screen(root)
        show_cart(root, cart, open_login, open_checkout)

    def open_checkout():
        clear_screen(root)
        show_checkout(root, cart, open_login)


    open_login()

    #Run GUI
    root.mainloop()

if __name__ == "__main__":
    main()