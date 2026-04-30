"""
Responsive Design / Layout Using CustomTkinter

Program: ResponsiveApp.py
Author: Hasmin D. Cuevas
Date: March 30, 2026
"""
import customtkinter as ctk

class ResponsiveApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Responsive Layout")
        self.geometry("800x600")
        
        # Configure grid to be responsive
        self.grid_columnconfigure(0, weight=1)  # Sidebar
        self.grid_columnconfigure(1, weight=3)  # Main content
        self.grid_rowconfigure(0, weight=1)
        
        # Sidebar
        self.sidebar = ctk.CTkFrame(self)
        self.sidebar.grid(row=0, column=0, sticky="nsew", padx=5, pady=5)
        
        ctk.CTkLabel(self.sidebar, text="Menu", font=("Arial", 20, "bold")).pack(pady=20)
        ctk.CTkButton(self.sidebar, text="Home").pack(pady=5, padx=10, fill="x")
        ctk.CTkButton(self.sidebar, text="Students").pack(pady=5, padx=10, fill="x")
        ctk.CTkButton(self.sidebar, text="Settings").pack(pady=5, padx=10, fill="x")
        
        # Main content area
        self.main_content = ctk.CTkFrame(self)
        self.main_content.grid(row=0, column=1, sticky="nsew", padx=5, pady=5)
        self.main_content.grid_columnconfigure(0, weight=1)
        self.main_content.grid_rowconfigure(1, weight=1)
        
        # Header
        header = ctk.CTkLabel(
            self.main_content, 
            text="Main Content Area",
            font=("Arial", 24)
        )
        header.grid(row=0, column=0, pady=20)
        
        # Content
        content = ctk.CTkTextbox(self.main_content)
        content.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        content.insert("1.0", "This area resizes with the window!")

if __name__ == "__main__":
    app = ResponsiveApp()
    app.mainloop()