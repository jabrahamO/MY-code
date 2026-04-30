"""
Laboratory Exercise 4 - Event Handling and Form Validation

Program: Abraham_Jheff_Jhoven_O_lab4.py
Author:  Abraham Jheff Jhoven O.
Date: April 6, 2026
"""
import customtkinter as ctk
from tkinter import messagebox

class LoginForm(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Login Form")
        self.geometry("400x500")
        
        self.create_form()
        
        # TODO: Create UI
    def create_form(self):
        
        # Form frame
        form_frame = ctk.CTkFrame(self)
        form_frame.pack(padx=20, pady=10, fill="both", expand=True)
        form_frame.grid_columnconfigure(1, weight=1)
        
        row = 0
        
        # UserName
        ctk.CTkLabel(form_frame, text="User Name:*").grid(row=row, column=0, padx=10, pady=10, sticky="w")
        self.name_entry = ctk.CTkEntry(form_frame, placeholder_text="Username")
        self.name_entry.grid(row=row, column=1, padx=10, pady=10, sticky="ew")
        row += 1
        
        # password
        ctk.CTkLabel(form_frame, text="Password:*").grid(row=row, column=0, padx=10, pady=10, sticky="w")
        self.email_entry = ctk.CTkEntry(form_frame, placeholder_text="password123",show="*")
        self.email_entry.grid(row=row, column=1, padx=10, pady=10, sticky="ew")
        row += 1
        
         # Terms checkbox
        self.terms_var = ctk.BooleanVar()
        self.terms_check = ctk.CTkCheckBox(
            form_frame,
            text="I accept the terms and conditions*",
            variable=self.terms_var
        )
        self.terms_check.grid(row=row, column=0, columnspan=2, padx=10, pady=20, sticky="w")
        row += 1
        
        # Buttons
        btn_frame = ctk.CTkFrame(self)
        btn_frame.pack(pady=20)
        
        ctk.CTkButton(btn_frame, text="Submit", command=self.submit_form, width=120).pack(side="left", padx=5)
        ctk.CTkButton(btn_frame, text="Clear", command=self.clear_form, width=120).pack(side="left", padx=5)
    
        
        
        # TODO: Add validation
        # TODO: Implement login logic
        
        pass

if __name__ == "__main__":
    app = LoginForm()
    app.mainloop()