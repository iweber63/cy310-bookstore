import tkinter as tk
from tkinter import messagebox

# PLACEHOLDER
BOOKS = [
    {
        "title": "The Great Gatsby",
        "publisher": "Scribner",
        "author": "F. Scott Fitzgerald",
        "BookId": "BK-101",
        "price": "$10.99",
    },
    {
        "title": "1984",
        "publisher": "Secker & Warburg",
        "author": "George Orwell",
        "BookId": "BK-102",
        "price": "$9.99",
    },
    {
        "title": "To Kill a Mockingbird",
        "publisher": "J.B. Lippincott & Co.",
        "author": "Harper Lee",
        "BookId": "BK-103",
        "price": "$12.50",
    },
]


class BookStoreApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Bookstore App")
        self.root.geometry("350x420")

        # Keep track of currently displayed filtered books
        self.filtered_books = []

        # Create the two main "pages" (Frames)
        self.search_frame = tk.Frame(self.root)
        self.details_frame = tk.Frame(self.root)

        self.setup_search_page()
        self.setup_details_page()

        # Start on the search page
        self.show_search_page()


    def show_search_page(self):
        self.details_frame.pack_forget()
        self.search_frame.pack(fill=tk.BOTH, expand=True)
        self.search_entry.focus()

    def show_details_page(self):
        # Check if an item is selected in the listbox
        selected_indices = self.listbox.curselection()
        if not selected_indices:
            messagebox.showwarning(
                "No Selection", "Please select a book from the list first."
            )
            return

        # Get the selected book's dictionary
        index = selected_indices[0]
        selected_book = self.filtered_books[index]

        # Update the labels on the description page
        self.lbl_title.config(text=f"Title: {selected_book['title']}")
        self.lbl_author.config(text=f"Author: {selected_book['author']}")
        self.lbl_publisher.config(
            text=f"Publisher: {selected_book['publisher']}"
        )
        self.lbl_book_id.config(text=f"Book ID: {selected_book['BookId']}")
        self.lbl_price.config(text=f"Price: {selected_book['price']}")

        # Store current book for checkout
        self.current_book = selected_book

        # Switch frames
        self.search_frame.pack_forget()
        self.details_frame.pack(fill=tk.BOTH, expand=True)

    def logout(self):
        # Placeholder for logout logic (e.g., returning to a login screen)
        messagebox.showinfo("Logged Out", "You have been logged out.")
        # Reset search and return to main view (or close app with self.root.destroy())
        self.search_var.set("")
        self.show_search_page()

    #Search Page
    def setup_search_page(self):
        # Top bar with Logout button
        top_bar = tk.Frame(self.search_frame)
        top_bar.pack(fill=tk.X, padx=10, pady=(10, 0))

        tk.Button(top_bar, text="Log Out", command=self.logout).pack(
            side=tk.RIGHT
        )

        # Search bar
        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", self.update_list)
        self.search_entry = tk.Entry(
            self.search_frame, textvariable=self.search_var
        )
        self.search_entry.pack(fill=tk.X, padx=10, pady=10)

        # Listbox
        self.listbox = tk.Listbox(self.search_frame)
        self.listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

        # Button to go to description page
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

        for book in BOOKS:
            if query in book["title"].lower():
                self.listbox.insert(tk.END, book["title"])
                self.filtered_books.append(book)

    #Description Page
    def setup_details_page(self):
        # Back and Logout buttons
        top_bar = tk.Frame(self.details_frame)
        top_bar.pack(fill=tk.X, padx=10, pady=10)

        tk.Button(top_bar, text="<- Back", command=self.show_search_page).pack(
            side=tk.LEFT
        )
        tk.Button(top_bar, text="Logout", command=self.logout).pack(
            side=tk.RIGHT
        )

        # Book details
        info_frame = tk.Frame(self.details_frame, padx=20, pady=10)
        info_frame.pack(fill=tk.BOTH, expand=True)

        self.lbl_title = tk.Label(
            info_frame,
            text="",
            wraplength=300,
            justify="left",
        )
        self.lbl_title.pack(anchor="w", pady=(0, 15))

        self.lbl_author = tk.Label(info_frame, text="")
        self.lbl_author.pack(anchor="w", pady=5)

        self.lbl_publisher = tk.Label(info_frame, text="")
        self.lbl_publisher.pack(anchor="w", pady=5)

        self.lbl_book_id = tk.Label(info_frame, text="")
        self.lbl_book_id.pack(anchor="w", pady=5)

        self.lbl_price = tk.Label(
            info_frame, text=""
        )
        self.lbl_price.pack(anchor="w", pady=(15, 5))

        # Cart Button
        cart_btn = tk.Button(
            self.details_frame,
            text="Add To Cart",
            command=self.cart,
        )
        cart_btn.pack(fill=tk.X, padx=20, pady=20)

    def cart(self):
        messagebox.showinfo(
            "Checkout",
            f"Proceeding to checkout for:\n{self.current_book['title']} ({self.current_book['price']})",
        )


# Run the application
if __name__ == "__main__":
    root = tk.Tk()
    app = BookStoreApp(root)
    root.mainloop()
