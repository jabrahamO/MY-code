"""
Starter file for form validation demo

Program: RegistrationForm.py
Author: Hasmin D. Cuevas
Date: April 4, 2026
"""
import customtkinter as ctk
from tkinter import messagebox
import re

class RegistrationForm(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Registration Form")
        self.geometry("500x500")
        
        self.create_form()
    
    def create_form(self):
        # Title
        title = ctk.CTkLabel(self, text="User Registration", font=("Arial", 24, "bold"))
        title.pack(pady=20)
        
        # Form frame
        form_frame = ctk.CTkFrame(self)
        form_frame.pack(padx=20, pady=10, fill="both", expand=True)
        form_frame.grid_columnconfigure(1, weight=1)
        
        row = 0
        
        # Name
        ctk.CTkLabel(form_frame, text="Full Name:*").grid(row=row, column=0, padx=10, pady=10, sticky="w")
        self.name_entry = ctk.CTkEntry(form_frame, placeholder_text="John Doe")
        self.name_entry.grid(row=row, column=1, padx=10, pady=10, sticky="ew")
        row += 1
        
        # Email
        ctk.CTkLabel(form_frame, text="Email:*").grid(row=row, column=0, padx=10, pady=10, sticky="w")
        self.email_entry = ctk.CTkEntry(form_frame, placeholder_text="john@example.com")
        self.email_entry.grid(row=row, column=1, padx=10, pady=10, sticky="ew")
        row += 1
        
        # Phone
        ctk.CTkLabel(form_frame, text="Phone:").grid(row=row, column=0, padx=10, pady=10, sticky="w")
        self.phone_entry = ctk.CTkEntry(form_frame, placeholder_text="555-1234")
        self.phone_entry.grid(row=row, column=1, padx=10, pady=10, sticky="ew")
        row += 1
        
        # Age
        ctk.CTkLabel(form_frame, text="Age:*").grid(row=row, column=0, padx=10, pady=10, sticky="w")
        self.age_entry = ctk.CTkEntry(form_frame, placeholder_text="18")
        self.age_entry.grid(row=row, column=1, padx=10, pady=10, sticky="ew")
        row += 1
        
        # Gender
        ctk.CTkLabel(form_frame, text="Gender:").grid(row=row, column=0, padx=10, pady=10, sticky="w")
        self.gender_var = ctk.StringVar(value="")
        gender_frame = ctk.CTkFrame(form_frame)
        gender_frame.grid(row=row, column=1, padx=10, pady=10, sticky="w")
        ctk.CTkRadioButton(gender_frame, text="Male", variable=self.gender_var, value="Male").pack(side="left", padx=5)
        ctk.CTkRadioButton(gender_frame, text="Female", variable=self.gender_var, value="Female").pack(side="left", padx=5)
        ctk.CTkRadioButton(gender_frame, text="Other", variable=self.gender_var, value="Other").pack(side="left", padx=5)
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
    
    def validate_email(self, email):
        """Validate email format"""
        """
        The pattern is a regular expression for a simple email validation:

				^ matches the start of the string
				[a-zA-Z0-9._%+-]+ matches one or more allowed username characters:
				letters a-zA-Z
				digits 0-9
				dot .
				underscore _
				percent %
				plus +
				hyphen -
				@ matches the literal at-sign
				[a-zA-Z0-9.-]+ matches one or more domain characters:
				letters
				digits
				dot
				hyphen
				\. matches a literal dot before the top-level domain
				[a-zA-Z]{2,} matches at least two letters for the TLD, like com, net, edu
				$ matches the end of the string
				"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def validate_age(self, age_str):
        """Validate age"""
        try:
            age = int(age_str)
            return 1 <= age <= 150
        except ValueError:
            return False
    
    def submit_form(self):
        # TODO: Validate form
        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()
        phone = self.phone_entry.get().strip()
        age = self.age_entry.get().strip()
        gender = self.gender_var.get().strip()
        terms = self.terms_var.get()
        
        errors=[]
        if not name:
            errors.append("Name is Required")
        elif len(name)<2:
            errors.append("NAme should atleast be two character long")
        
        if not email:
            errors.append("Email is required")
        elif not self.validate_email:
            errors.append("Invalid Email Format")
            
        if not age:
            errors.append("Age")
    
    def clear_form(self):
        """Clear all form fields"""
        self.name_entry.delete(0, 'end')
        self.email_entry.delete(0, 'end')
        self.phone_entry.delete(0, 'end')
        self.age_entry.delete(0, 'end')
        self.gender_var.set("")
        self.terms_var.set(False)

if __name__ == "__main__":
    app = RegistrationForm()
    app.mainloop()