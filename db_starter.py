"""
Database Starter Code for Library Books Application
This code sets up the basic structure of a GUI application using CustomTkinter and connects to an SQLite database. The application is designed to manage a library of books, allowing users to add, update, delete, and view book records.

Program: db_starter.py
Author: Hasmin D. Cuevas
Date: April 13, 2026
"""
import sqlite3
from CTkTreeview import CTkTreeview
import customtkinter as ctk
import tkinter.messagebox

app = ctk.CTk()
app.title("Library Books")
app.geometry("780x520")

conn = sqlite3.connect("library.db")
cursor = conn.cursor()


def clear_fields():
    titleEntry.delete(0, ctk.END)
    authorEntry.delete(0, ctk.END)
    yearEntry.delete(0, ctk.END)
    genreEntry.delete(0, ctk.END)
    
def add_book():
    title = titleEntry.get().strip()
    author = authorEntry.get().strip()
    year = yearEntry.get().strip()
    genre = genreEntry.get().strip()

    if not title or not author:
        tkinter.messagebox.showerror("Error", "Title and Author are required.")
        return

    cursor.execute(
        "INSERT INTO books (title, author, year, genre) VALUES (?, ?, ?, ?)",
        (title, author, year, genre),
    )
    conn.commit()

def load_books():
    # Clear existing data in table
    for row_id in booksTable.get_children():
        booksTable.delete(row_id)

    # get all books from database
    cursor.execute("SELECT * FROM books")
    rows = cursor.fetchall()
    # insert books into table
    for row in rows:
        booksTable.insert("", "end", values=row)

    
    # TODO: load books in table (TreeView)
    load_books
    clear_fields()
    tkinter.messagebox.showinfo("Success", "Book added successfully.")

def get_selected_item():
    selected = booksTable.focus()
    if selected:
        return selected

    selected_items = booksTable.selection()
    if selected_items:
        return selected_items[0]
    return None

def on_tree_select(_event=None):
    selected = get_selected_item()
    if not selected:
        return

    values = booksTable.item(selected, "values")
    if not values:
        return

    clear_fields()
    titleEntry.insert(0, values[1])
    authorEntry.insert(0, values[2])
    yearEntry.insert(0, "" if values[3] is None else str(values[3]))
    genreEntry.insert(0, "" if values[4] is None else str(values[4]))

def update_book():
    selected = get_selected_item()
    if not selected:
        tkinter.messagebox.showerror("Error", "No book selected.")
        return

    values = booksTable.item(selected, "values")
    if not values:
        tkinter.messagebox.showerror("Error", "Selected item has no data.")
        return

    book_id = values[0]
    title = titleEntry.get().strip()
    author = authorEntry.get().strip()
    year = yearEntry.get().strip()
    genre = genreEntry.get().strip()

    if not title or not author:
        tkinter.messagebox.showerror("Error", "Title and Author are required.")
        return

    cursor.execute(
        "UPDATE books SET title=?, author=?, year=?, genre=? WHERE id=?",
        (title, author, year, genre, book_id),
    )
    conn.commit()

    load_books()
    clear_fields()
    tkinter.messagebox.showinfo("Success", "Book updated successfully.")
    
def delete_book():
    selected = get_selected_item()
    if not selected:
        tkinter.messagebox.showwarning("No Selection", "Select a record in the table first.")
        return

    row_values = booksTable.item(selected, "values")
    if not row_values:
        tkinter.messagebox.showwarning("No Selection", "Select a valid record in the table.")
        return

    book_id = row_values[0]
    book_title = row_values[1]
    should_delete = tkinter.messagebox.askyesno(
        "Confirm Delete", f"Delete '{book_title}' (ID: {book_id})?"
    )
    if not should_delete:
        return

    cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
    conn.commit()

    load_books()
    clear_fields()
    tkinter.messagebox.showinfo("Success", "Book deleted successfully.")
 
# TODO: Attach delete_book() in your Delete Button


formFrame = ctk.CTkFrame(app)
formFrame.pack(fill = "x", padx=10, pady=10)
formFrame.columnconfigure(0, weight = 1)
formFrame.columnconfigure(1, weight = 4)
formFrame.columnconfigure(2, weight = 1)
formFrame.columnconfigure(3, weight = 4)
titleLabel = ctk.CTkLabel(formFrame, text = "Title")
titleEntry = ctk.CTkEntry(formFrame)
authorLabel = ctk.CTkLabel(formFrame, text = "Author")
authorEntry = ctk.CTkEntry(formFrame)
yearLabel = ctk.CTkLabel(formFrame, text = "Year")
yearEntry = ctk.CTkEntry(formFrame)
genreLabel = ctk.CTkLabel(formFrame, text = "Genre")
genreEntry = ctk.CTkEntry(formFrame)
titleLabel.grid(column=0, row=0, sticky="w", padx=10, pady=5)
titleEntry.grid(column=1, row=0, sticky="ew", padx=10, pady=5)
authorLabel.grid(column=2, row=0, sticky="w", padx=10, pady=5)
authorEntry.grid(column=3, row=0, sticky="ew", padx=10, pady=5)
yearLabel.grid(column=0, row=1, sticky="w", padx=10, pady=5)
yearEntry.grid(column=1, row=1, sticky="ew", padx=10, pady=5)
genreLabel.grid(column=2, row=1, sticky="w", padx=10, pady=5)
genreEntry.grid(column=3, row=1, sticky="ew", padx=10, pady=5)

buttonsFrame = ctk.CTkFrame(app)
buttonsFrame.pack(fill = "x", padx=10, pady=10)
btnAdd = ctk.CTkButton(buttonsFrame, text="Add Book", command=add_book)
btnUpdate = ctk.CTkButton(buttonsFrame, text="Update Book", command=update_book)
btnDelete = ctk.CTkButton(buttonsFrame, text="Delete Book",command= delete_book)
btnClear = ctk.CTkButton(buttonsFrame, text="Clear Fields", command=clear_fields)
btnAdd.pack(side="left", padx=10, pady=10, fill="x", expand=True)
btnUpdate.pack(side="left", padx=10, pady=10, fill="x", expand=True)
btnDelete.pack(side="left", padx=10, pady=10, fill="x", expand=True)
btnClear.pack(side="left", padx=10, pady=10, fill="x", expand=True)

column_names = ["ID", "Title", "Author", "Year", "Genre"]
booksTable = CTkTreeview(app, columns=column_names, show="headings")
for col in column_names:
    booksTable.heading(col, text=col.title(), anchor='w')
booksTable.pack(fill="both", expand=True, padx=10, pady=10)

booksTable.bind("<<TreeviewSelect>>", on_tree_select)
booksTable.bind("<ButtonRelease-1>", on_tree_select)
load_books()
app.mainloop()