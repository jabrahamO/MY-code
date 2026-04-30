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
btnAdd = ctk.CTkButton(buttonsFrame, text="Add Book")
btnUpdate = ctk.CTkButton(buttonsFrame, text="Update Book")
btnDelete = ctk.CTkButton(buttonsFrame, text="Delete Book")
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

app.mainloop()