import customtkinter as ctk
from model import BookModel
from view import BookView
from controller import BookController

def main():
    """Application entry point"""
    
    # Set appearance mode and theme
    ctk.set_appearance_mode("dark")  # "light", "dark", or "system"
    ctk.set_default_color_theme("blue")  # "blue", "green", "dark-blue"
    
    # Create the main window
    root = ctk.CTk()
    
    # Create MVC components
    model = BookModel('library.db')
    view = BookView(root)
    controller = BookController(model, view)
    
    # Start the application
    root.mainloop()

if __name__ == '__main__':
    main()