
import tkinter as tk
from tkinter import messagebox
from decimal import Decimal

from Backend.transactions import CheckoutPriceChanged, create_transactions


def show_checkout(root, cart, current_user, on_browse, on_logout):

    root.configure(bg="white")

    if not current_user:
        messagebox.showerror("Error", "You must be logged in.")
        on_logout()
        return

    label = tk.Label(
        root,
        text="Checkout",
        bg="white",
        font=("Arial", 16, "bold")
    )
    label.grid(row=0, column=1, pady=10)

    if not cart:
        tk.Label(
            root,
            text="Your cart is empty.",
            bg="white"
        ).grid(row=1, column=1)

    listbox = tk.Listbox(
        root,
        height=max(1, len(cart)),
        width=45
    )
    listbox.grid(row=1, column=1, padx=10, pady=10)

    price_label = tk.Label(
        root,
        bg="white",
        font=("Arial", 12, "bold")
    )
    price_label.grid(row=2, column=1, pady=10)

    def refresh_prices():
        prices = [Decimal(str(item[4]).replace("$", "")) for item in cart]
        total = sum(prices, Decimal("0.00"))
        listbox.delete(0, tk.END)
        for item, price in zip(cart, prices):
            listbox.insert(tk.END, f"{item[0]} - ${price:.2f}")
        price_label.configure(text=f"Total: ${total:.2f}")
        return prices, total

    prices, total = refresh_prices()

    def complete_purchase():
        nonlocal prices, total

        if not cart:
            messagebox.showwarning(
                "Empty Cart",
                "There are no books to purchase."
            )
            return

        account_id = current_user.get("account_id")

        if not account_id:
            messagebox.showerror(
                "Error",
                "Unable to identify your account."
            )
            return

        book_ids = [item[3] for item in cart]

        confirmed = messagebox.askyesno(
            "Confirm Purchase",
            f"Purchase {len(book_ids)} book(s) "
            f"for ${total:.2f}?"
        )

        if not confirmed:
            return

        try:
            success = create_transactions(account_id, book_ids, expected_prices=prices)
        except CheckoutPriceChanged as error:
            cart[:] = [(*item[:4], price) for item, price in zip(cart, error.prices)]
            prices, total = refresh_prices()
            messagebox.showwarning(
                "Prices Changed",
                "Review the updated total and confirm again if you still want to buy these books."
            )
            return

        if success:
            cart.clear()

            messagebox.showinfo(
                "Purchase Successful",
                "Your purchase was completed successfully!"
            )

            on_browse()

        else:
            messagebox.showerror(
                "Purchase Failed",
                "Your purchase could not be completed. "
                "Your cart has been preserved."
            )

    checkout_button = tk.Button(
        root,
        text="Confirm Purchase",
        width=20,
        command=complete_purchase
    )
    checkout_button.grid(row=4, column=1, pady=15)

    browse = tk.Button(
        root,
        text="Continue Browsing",
        command=on_browse
    )
    browse.grid(row=12, column=0, padx=10, pady=10)

    logout = tk.Button(
        root,
        text="Logout",
        command=on_logout
    )
    logout.grid(row=12, column=2, padx=10, pady=10)
