import tkinter as tk
from tkinter import messagebox


class BookStoreApp:
    def __init__(self, root, books=None):
        self.root = root
        self.root.title("Bookstore App")
        self.root.geometry("350x420")

        # Each book entry is expected as: (title, publisher, author, book_id, price)
        self.books = books if books is not None else []
        self.filtered_books = []
        self.current_book = None

        self.search_frame = tk.Frame(self.root)
        self.details_frame = tk.Frame(self.root)
        self.setup_search_page()
        self.setup_details_page()

        self.show_search_page()

    def set_books(self, books):
        self.books = books if books is not None else []
        self.update_list()

    def show_search_page(self):
        self.details_frame.pack_forget()
        self.search_frame.pack(fill=tk.BOTH, expand=True)
        self.search_entry.focus()

    def show_details_page(self):
        selected_indices = self.listbox.curselection()
        if not selected_indices:
            messagebox.showwarning(
                "No Selection", "Please select a book from the list first."
            )
            return

        index = selected_indices[0]
        selected_book = self.filtered_books[index]
        title, publisher, author, book_id, price = selected_book

        self.lbl_title.config(text=f"Title: {title}")
        self.lbl_author.config(text=f"Author: {author}")
        self.lbl_publisher.config(text=f"Publisher: {publisher}")
        self.lbl_book_id.config(text=f"Book ID: {book_id}")
        self.lbl_price.config(text=f"Price: {price}")

        self.current_book = selected_book

        self.search_frame.pack_forget()
        self.details_frame.pack(fill=tk.BOTH, expand=True)

    def logout(self):
        messagebox.showinfo("Logged Out", "You have been logged out.")
        self.search_var.set("")
        self.show_search_page()

    def setup_search_page(self):
        top_bar = tk.Frame(self.search_frame)
        top_bar.pack(fill=tk.X, padx=10, pady=(10, 0))
        tk.Button(top_bar, text="Log Out", command=self.logout).pack(side=tk.RIGHT)

        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", self.update_list)
        self.search_entry = tk.Entry(self.search_frame, textvariable=self.search_var)
        self.search_entry.pack(fill=tk.X, padx=10, pady=10)

        self.listbox = tk.Listbox(self.search_frame)
        self.listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

        view_btn = tk.Button(
            self.search_frame,
            text="View Book Details",
            command=self.show_details_page,
        )
        view_btn.pack(fill=tk.X, padx=10, pady=(0, 10))

        self.update_list()

    def update_list(self, *args):
        query = self.search_var.get().lower()
        self.listbox.delete(0, tk.END)
        self.filtered_books.clear()

        for book in self.books:
            title = str(book[0]) if len(book) > 0 else ""
            if query in title.lower():
                self.listbox.insert(tk.END, title)
                self.filtered_books.append(book)

    def setup_details_page(self):
        top_bar = tk.Frame(self.details_frame)
        top_bar.pack(fill=tk.X, padx=10, pady=10)
        tk.Button(top_bar, text="<- Back", command=self.show_search_page).pack(
            side=tk.LEFT
        )
        tk.Button(top_bar, text="Logout", command=self.logout).pack(side=tk.RIGHT)

        info_frame = tk.Frame(self.details_frame, padx=20, pady=10)
        info_frame.pack(fill=tk.BOTH, expand=True)

        self.lbl_title = tk.Label(info_frame, text="", wraplength=300, justify="left")
        self.lbl_title.pack(anchor="w", pady=(0, 15))
        self.lbl_author = tk.Label(info_frame, text="")
        self.lbl_author.pack(anchor="w", pady=5)
        self.lbl_publisher = tk.Label(info_frame, text="")
        self.lbl_publisher.pack(anchor="w", pady=5)
        self.lbl_book_id = tk.Label(info_frame, text="")
        self.lbl_book_id.pack(anchor="w", pady=5)
        self.lbl_price = tk.Label(info_frame, text="")
        self.lbl_price.pack(anchor="w", pady=(15, 5))

        cart_btn = tk.Button(
            self.details_frame,
            text="Add To Cart",
            command=self.cart,
        )
        cart_btn.pack(fill=tk.X, padx=20, pady=20)

    def cart(self):
        if not self.current_book:
            return
        title, _, _, _, price = self.current_book
        messagebox.showinfo(
            "Checkout",
            f"Proceeding to checkout for:\n{title} ({price})",
        )


if __name__ == "__main__":
    # PLACEHOLDER INFO
    TEMP_BOOKS = [
        ("The Great Gatsby", "Scribner", "F. Scott Fitzgerald", "BK-101", "$10.99"),
        ("1984", "Secker & Warburg", "George Orwell", "BK-102", "$9.99"),
        ("To Kill a Mockingbird", "J.B. Lippincott & Co.", "Harper Lee", "BK-103", "$12.50"),
        ("Dune", "Chilton Books", "Frank Herbert", "BK-104", "$14.99"),
        ("Pride and Prejudice", "T. Egerton", "Jane Austen", "BK-105", "$8.49"),
        ("The Hobbit", "George Allen & Unwin", "J.R.R. Tolkien", "BK-106", "$11.25"),
        ("Fahrenheit 451", "Ballantine Books", "Ray Bradbury", "BK-107", "$10.49"),
        ("Brave New World", "Chatto & Windus", "Aldous Huxley", "BK-108", "$11.99"),
    ]

    root = tk.Tk()
    app = BookStoreApp(root, books=TEMP_BOOKS)
    root.mainloop()
