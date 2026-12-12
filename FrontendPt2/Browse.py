import tkinter as tk

# PLACEHOLDER Book Titles variable
BOOKS = [
    "PlaceHolder",
    "PlaceHolder2",
    "PlaceHolder3",
]


def update_list(*args):
  query = search_var.get().lower()
  listbox.delete(0, tk.END)
  for book in BOOKS:
    if query in book.lower():
      listbox.insert(tk.END, book)


# Window
root = tk.Tk()
root.title("Search Bar App")
root.geometry("300x350")

# Search bar
search_var = tk.StringVar()
search_var.trace_add("write", update_list)

search_entry = tk.Entry(root, textvariable=search_var)
search_entry.pack(fill=tk.X, padx=10, pady=10)
search_entry.focus()

# Display
listbox = tk.Listbox(root)
listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))

# Populate initial list
update_list()

root.mainloop()
