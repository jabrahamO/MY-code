""""
Author: Carillo, SMITH AJ V./ abraham jheff jhoven
Date: Apil 6, 2026
Lab: Exercise 
"""

import customtkinter as ctk

app = ctk.CTk()
app.title("Responsive Layout")
app.geometry("800x400")

ctk.set_appearance_mode("system")

app.grid_rowconfigure(0, weight=1)
app.grid_columnconfigure(0, weight=2)
app.grid_columnconfigure(1, weight=3)

# MENU FRAME
btnFrame = ctk.CTkFrame(app)
btnFrame.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

menuFrame = ctk.CTkLabel(btnFrame, text="MENU", font=ctk.CTkFont(size=20, weight="bold"))
menuFrame.pack(pady=10)

btnHome = ctk.CTkButton(btnFrame, text="HOME")
btnHome.pack(pady=10, fill="x", padx=10)

btnSettings = ctk.CTkButton(btnFrame, text="SETTINGS")
btnSettings.pack(pady=10, fill="x", padx=10)

btnstudents = ctk.CTkButton(btnFrame, text="STUDENTS")
btnstudents.pack(pady=10, fill="x", padx=10)

# MAIN FRAME
MainFrame = ctk.CTkFrame(app)
MainFrame.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

mainContainLabel = ctk.CTkLabel(MainFrame, text="Main Content Area",
font=ctk.CTkFont(size=20, weight="bold"))
mainContainLabel.pack(pady=10)

textBox = ctk.CTkTextbox(MainFrame)
textBox.pack(pady=10, fill="both", expand=True, padx=10)

app.mainloop()