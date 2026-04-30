"""


Program: Abraham_JheffJhoven_ Laboratory_Exercise#5
Author: Abraham Jheff Jhoven
Date: April 15, 2026
"""
from optparse import Values
import sqlite3
from tkinter.tix import LabelEntry
from CTkTreeview import CTkTreeview
import customtkinter as ctk
import tkinter.messagebox

app = ctk.CTk()
app.title("Contacts table")
app.geometry("780x520")

conn = sqlite3.connect("contacts.db")
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS contacts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        phome TEXT NOT NULL,
        email TEXT,
        address TEXT,
        notes TEXT
    )
''')
conn.commit()


def clear_fields():
    nameEntry.delete(0, ctk.END)
    phoneEntry.delete(0, ctk.END)
    emailEntry.delete(0, ctk.END)
    addressEntry.delete(0, ctk.END)
    notesEntry.delete(0, ctk.END)

def load_contact():
    # Clear existing data in table
    for row_id in contactsTable.get_children():
        contactsTable.delete(row_id)

    # get all books from database
    cursor.execute("SELECT * FROM contacts")
    rows = cursor.fetchall()
    # insert books into table
    for row in rows:
        contactsTable.insert("", "end", values=row)


    

def add_contact():
    name = nameEntry.get().strip()
    phone = phoneEntry.get().strip()
    email = emailEntry.get().strip()
    address = addressEntry.get().strip()
    notes = notesEntry.get().strip()

    if not name or not phone:
        tkinter.messagebox.showerror("Error", "Title and Author are required.")
        return

    cursor.execute(
        "INSERT INTO contacts (name, phone, email, address) VALUES (?, ?, ?, ?)",
        (name, phone, email, address),
    )
    conn.commit()



def get_selected_item():
    selected = contactsTable.focus()
    if selected:
        return selected

    selected_items = contactsTable.selection()
    if selected_items:
        return selected_items[0]
    return None

def on_tree_select(_event=None):
    selected = get_selected_item()
    if not selected:
        return

    values = contactsTable.item(selected, "values")
    if not values:
        return

def clear_fields():
    nameEntry.insert(0, ctk.END)
    phoneEntry.insert(0, ctk.END)
    emailEntry.insert(0, "" if Values[3] is None else str(Values[3]))
    addressEntry.insert(0, "" if Values[4] is None else str(Values[4]))

def update_contacts():
    selected = get_selected_item()
    if not selected:
        tkinter.messagebox.showerror("Error", "No contacts selected.")
        return

    values = contactsTable.item(selected, "values")
    if not values:
        tkinter.messagebox.showerror("Error", "Selected item has no data.")
        return

    contacts_id = values[0]
    name = nameEntry.get().strip()
    phone = phoneEntry.get().strip()
    email = emailEntry.get().strip()
    address = addressEntry.get().strip()

    if not name or not phone:
        tkinter.messagebox.showerror("Error", "Title and Author are required.")
        return

    cursor.execute(
        "UPDATE contacts SET name=?, phone=?, email=?, addres=? WHERE id=?",
        (name, phone, email, address, contacts_id),
    )
    conn.commit()

    load_contact()
    clear_fields()
    tkinter.messagebox.showinfo("Success", "Contact updated successfully.")
    
def delete_contacts():
    selected = get_selected_item()
    if not selected:
        tkinter.messagebox.showwarning("No Selection", "Select a record in the table first.")
        return

    row_values = contactsTable.item(selected, "values")
    if not row_values:
        tkinter.messagebox.showwarning("No Selection", "Select a valid record in the table.")
        return

    contacts_id = row_values[0]
    contacts_name = row_values[1]
    should_delete = tkinter.messagebox.askyesno(
        "Confirm Delete", f"Delete '{contacts_name}' (ID: {contacts_id})?"
    )
    if not should_delete:
        return

    cursor.execute("DELETE FROM contacts WHERE id = ?", (contacts_id,))
    conn.commit()

    load_contact()
    clear_fields()
    tkinter.messagebox.showinfo("Success", "Contact deleted successfully.")
 
# TODO: Attach delete_book() in your Delete Button


formFrame = ctk.CTkFrame(app)
formFrame.pack(fill = "x", padx=10, pady=10)
formFrame.columnconfigure(0, weight = 1)
formFrame.columnconfigure(1, weight = 4)
formFrame.columnconfigure(2, weight = 1)
formFrame.columnconfigure(3, weight = 4)
nameLabel = ctk.CTkLabel(formFrame, text = "Name")
nameEntry = ctk.CTkEntry(formFrame)
phoneLabel = ctk.CTkLabel(formFrame, text = "Phone")
phoneEntry = ctk.CTkEntry(formFrame)
emailLabel = ctk.CTkLabel(formFrame, text = "Email")
emailEntry = ctk.CTkEntry(formFrame)
addressLabel = ctk.CTkLabel(formFrame, text = "Addres")
addressEntry = ctk.CTkEntry(formFrame)
notesLabel = ctk.CTkLabel(formFrame, text = "Name")
notesEntry = ctk.CTkEntry(formFrame)
nameLabel.grid(column=0, row=0, sticky="w", padx=10, pady=5)
nameEntry.grid(column=1, row=0, sticky="ew", padx=10, pady=5)
phoneLabel.grid(column=2, row=0, sticky="w", padx=10, pady=5)
phoneEntry.grid(column=3, row=0, sticky="ew", padx=10, pady=5)
emailLabel.grid(column=0, row=1, sticky="w", padx=10, pady=5)
emailEntry.grid(column=1, row=1, sticky="ew", padx=10, pady=5)
addressLabel.grid(column=2, row=1, sticky="w", padx=10, pady=5)
addressEntry.grid(column=3, row=1, sticky="ew", padx=10, pady=5)
notesLabel.grid(column=4, row=1, sticky="w", padx=10, pady=5)
notesEntry.grid(column=4, row=1, sticky="ew", padx=10, pady=5)

buttonsFrame = ctk.CTkFrame(app)
buttonsFrame.pack(fill = "x", padx=10, pady=10)
btnAdd = ctk.CTkButton(buttonsFrame, text="Add Contact", command=add_contact)
btnUpdate = ctk.CTkButton(buttonsFrame, text="Update Contact", command=update_contacts)
btnDelete = ctk.CTkButton(buttonsFrame, text="Delete Contact",command= delete_contacts)
btnClear = ctk.CTkButton(buttonsFrame, text="View Contact", command=clear_fields)
btnAdd.pack(side="left", padx=10, pady=10, fill="x", expand=True)
btnUpdate.pack(side="left", padx=10, pady=10, fill="x", expand=True)
btnDelete.pack(side="left", padx=10, pady=10, fill="x", expand=True)
btnClear.pack(side="left", padx=10, pady=10, fill="x", expand=True)

column_names = ["ID", "Name", "Phone", "Email", "Address"]
contactsTable = CTkTreeview(app, columns=column_names, show="headings")
for col in column_names:
    contactsTable.heading(col, text=col.title(), anchor='w')
contactsTable.pack(fill="both", expand=True, padx=10, pady=10)

contactsTable.bind("<<TreeviewSelect>>", on_tree_select)
contactsTable.bind("<ButtonRelease-1>", on_tree_select)
load_contact()
app.mainloop()