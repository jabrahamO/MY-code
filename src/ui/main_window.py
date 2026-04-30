import customtkinter as ctk


#main_window.py



app = ctk.CTk()
app.title("Student Management System")
app.geometry("780x520")

formFrame = ctk.CTkFrame(app)
formFrame.pack(fill= "x",padx=10,pady=10)
formFrame.columnconfigure(0, weight = 1)
formFrame.columnconfigure(1, weight = 2)
formFrame.columnconfigure(2, weight = 1)


# Id entry
idLabel = ctk.CTkLabel(formFrame, text = "ID entry")
idEntry = ctk.CTkEntry(formFrame)
# Id entry settings
idLabel.grid(column=0, row=0, sticky="w", padx=10, pady=5)
idEntry.grid(column=1, row=0, sticky="ew", padx=10, pady=5)

# student name
nameLabel = ctk.CTkLabel(formFrame, text = "Name entry")
nameEntry = ctk.CTkEntry(formFrame)
# student name settings
nameLabel.grid(column=0, row=1, sticky="w", padx=10, pady=5)
nameEntry.grid(column=1, row=1, sticky="ew", padx=10, pady=5)

# student Age entry
ageLabel = ctk.CTkLabel(formFrame, text = "Age entry")
ageEntry = ctk.CTkEntry(formFrame)
# student Age entry settings
ageLabel.grid(column=0, row=2, sticky="w", padx=10, pady=5)
ageEntry.grid(column=1, row=2, sticky="ew", padx=10, pady=5)

#freme for button
buttonsFrame = ctk.CTkFrame(app)
buttonsFrame.pack(fill = "x", padx=10, pady=10)

# button for add student and setting
btnAdd = ctk.CTkButton(buttonsFrame, text="Add Student")
btnAdd.pack(side="left", padx=10, pady=10, fill="x", expand=True)

# button for view student and setting
btnview = ctk.CTkButton(buttonsFrame, text="View Students")
btnview.pack(side="left", padx=10, pady=10, fill="x", expand=True)

# button for search student and setting
btnsearch = ctk.CTkButton(buttonsFrame, text="Search Student")
btnsearch.pack(side="left", padx=10, pady=10, fill="x", expand=True)

# button for delete student and setting
btndelete = ctk.CTkButton(buttonsFrame, text="Delete Student")
btndelete.pack(side="left", padx=10, pady=10, fill="x", expand=True)



app.mainloop()