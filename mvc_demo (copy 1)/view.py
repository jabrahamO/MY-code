import customtkinter as ctk
from CTkTreeview import CTkTreeview
from tkinter import messagebox
from typing import Callable, List, Tuple, Optional

class BookView:
    """
    View: Handles all GUI elements and user interaction
    No business logic or database code here
    """
    
    def __init__(self, root: ctk.CTk):
        self.root = root
        self.root.title("Library Books - MVC")
        self.root.geometry("900x600")
        
        # Callbacks (will be set by Controller)
        self.on_add_book: Callable = None
        self.on_update_book: Callable = None
        self.on_delete_book: Callable = None
        self.on_clear_fields: Callable = None
        self.on_refresh: Callable = None
        self.on_search: Callable = None
        self.on_book_select: Callable = None
        
        self._create_widgets()
    
    def _create_widgets(self):
        """Create all GUI widgets"""
        
        # === Form Frame ===
        form_frame = ctk.CTkFrame(self.root)
        form_frame.pack(fill="x", padx=10, pady=10)
        form_frame.columnconfigure(0, weight=1)
        form_frame.columnconfigure(1, weight=4)
        form_frame.columnconfigure(2, weight=1)
        form_frame.columnconfigure(3, weight=4)
        
        # Title
        ctk.CTkLabel(form_frame, text="Title").grid(
            column=0, row=0, sticky="w", padx=10, pady=5
        )
        self.title_entry = ctk.CTkEntry(form_frame)
        self.title_entry.grid(column=1, row=0, sticky="ew", padx=10, pady=5)
        
        # Author
        ctk.CTkLabel(form_frame, text="Author").grid(
            column=2, row=0, sticky="w", padx=10, pady=5
        )
        self.author_entry = ctk.CTkEntry(form_frame)
        self.author_entry.grid(column=3, row=0, sticky="ew", padx=10, pady=5)
        
        # Year
        ctk.CTkLabel(form_frame, text="Year").grid(
            column=0, row=1, sticky="w", padx=10, pady=5
        )
        self.year_entry = ctk.CTkEntry(form_frame)
        self.year_entry.grid(column=1, row=1, sticky="ew", padx=10, pady=5)
        
        # Genre
        ctk.CTkLabel(form_frame, text="Genre").grid(
            column=2, row=1, sticky="w", padx=10, pady=5
        )
        self.genre_entry = ctk.CTkEntry(form_frame)
        self.genre_entry.grid(column=3, row=1, sticky="ew", padx=10, pady=5)
        
        # === Search Frame ===
        search_frame = ctk.CTkFrame(self.root)
        search_frame.pack(fill="x", padx=10, pady=(0, 10))
        
        ctk.CTkLabel(search_frame, text="Search:").pack(
            side="left", padx=(10, 5), pady=10
        )
        self.search_entry = ctk.CTkEntry(search_frame, placeholder_text="Search by title, author, or genre...")
        self.search_entry.pack(side="left", fill="x", expand=True, padx=5, pady=10)
        
        ctk.CTkButton(
            search_frame, text="Search", width=100,
            command=self._handle_search
        ).pack(side="left", padx=5, pady=10)
        
        ctk.CTkButton(
            search_frame, text="Show All", width=100,
            command=self._handle_refresh
        ).pack(side="left", padx=(5, 10), pady=10)
        
        # === Buttons Frame ===
        buttons_frame = ctk.CTkFrame(self.root)
        buttons_frame.pack(fill="x", padx=10, pady=(0, 10))
        
        self.btn_add = ctk.CTkButton(
            buttons_frame, text="Add Book", command=self._handle_add
        )
        self.btn_add.pack(side="left", padx=10, pady=10, fill="x", expand=True)
        
        self.btn_update = ctk.CTkButton(
            buttons_frame, text="Update Book", command=self._handle_update
        )
        self.btn_update.pack(side="left", padx=10, pady=10, fill="x", expand=True)
        
        self.btn_delete = ctk.CTkButton(
            buttons_frame, text="Delete Book", command=self._handle_delete,
            fg_color="#d32f2f", hover_color="#b71c1c"
        )
        self.btn_delete.pack(side="left", padx=10, pady=10, fill="x", expand=True)
        
        self.btn_clear = ctk.CTkButton(
            buttons_frame, text="Clear Fields", command=self._handle_clear
        )
        self.btn_clear.pack(side="left", padx=10, pady=10, fill="x", expand=True)
        
        # === Table Frame ===
        table_frame = ctk.CTkFrame(self.root)
        table_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        
        # Table
        column_names = ["ID", "Title", "Author", "Year", "Genre"]
        self.books_table = CTkTreeview(
            table_frame, columns=column_names, show="headings"
        )
        
        # Configure columns
        self.books_table.heading("ID", text="ID", anchor='w')
        self.books_table.heading("Title", text="Title", anchor='w')
        self.books_table.heading("Author", text="Author", anchor='w')
        self.books_table.heading("Year", text="Year", anchor='w')
        self.books_table.heading("Genre", text="Genre", anchor='w')
        
        # Set column widths
        self.books_table.column("ID", width=50)
        self.books_table.column("Title", width=250)
        self.books_table.column("Author", width=200)
        self.books_table.column("Year", width=80)
        self.books_table.column("Genre", width=150)
        
        self.books_table.pack(fill="both", expand=True, padx=5, pady=5)
        
        # Bind selection events
        self.books_table.bind("<<TreeviewSelect>>", self._on_tree_select)
        self.books_table.bind("<ButtonRelease-1>", self._on_tree_select)
        
        # === Status Bar ===
        self.status_frame = ctk.CTkFrame(self.root)
        self.status_frame.pack(fill="x", side="bottom")
        
        self.status_label = ctk.CTkLabel(
            self.status_frame, text="Ready", anchor="w"
        )
        self.status_label.pack(fill="x", padx=10, pady=5)
    
    # === Event Handlers (call Controller) ===
    
    def _handle_add(self):
        """Called when Add button is clicked"""
        if self.on_add_book:
            self.on_add_book()
    
    def _handle_update(self):
        """Called when Update button is clicked"""
        if self.on_update_book:
            self.on_update_book()
    
    def _handle_delete(self):
        """Called when Delete button is clicked"""
        if self.on_delete_book:
            self.on_delete_book()
    
    def _handle_clear(self):
        """Called when Clear button is clicked"""
        if self.on_clear_fields:
            self.on_clear_fields()
    
    def _handle_search(self):
        """Called when Search button is clicked"""
        if self.on_search:
            self.on_search()
    
    def _handle_refresh(self):
        """Called when Show All button is clicked"""
        if self.on_refresh:
            self.on_refresh()
    
    def _on_tree_select(self, event=None):
        """Called when a row is selected"""
        if self.on_book_select:
            self.on_book_select()
    
    # === Public Methods (used by Controller) ===
    
    def get_form_data(self) -> dict:
        """
        Get data from input form
        
        Returns:
            Dictionary with form data
        """
        return {
            'title': self.title_entry.get(),
            'author': self.author_entry.get(),
            'year': self.year_entry.get(),
            'genre': self.genre_entry.get()
        }
    
    def set_form_data(self, title: str = "", author: str = "", 
                     year: str = "", genre: str = ""):
        """
        Set data in input form
        
        Args:
            title: Book title
            author: Book author
            year: Publication year
            genre: Book genre
        """
        self.clear_form()
        self.title_entry.insert(0, title)
        self.author_entry.insert(0, author)
        self.year_entry.insert(0, year)
        self.genre_entry.insert(0, genre)
    
    def clear_form(self):
        """Clear all input fields"""
        self.title_entry.delete(0, ctk.END)
        self.author_entry.delete(0, ctk.END)
        self.year_entry.delete(0, ctk.END)
        self.genre_entry.delete(0, ctk.END)
    
    def get_search_term(self) -> str:
        """Get search term"""
        return self.search_entry.get()
    
    def clear_search(self):
        """Clear search field"""
        self.search_entry.delete(0, ctk.END)
    
    def get_selected_book_id(self) -> Optional[int]:
        """
        Get ID of selected book
        
        Returns:
            Book ID or None if no selection
        """
        # Try focus first
        selected = self.books_table.focus()
        if not selected:
            # Try selection
            selected_items = self.books_table.selection()
            if selected_items:
                selected = selected_items[0]
            else:
                return None
        
        values = self.books_table.item(selected, "values")
        if values:
            return int(values[0])
        return None
    
    def get_selected_book_data(self) -> Optional[Tuple]:
        """
        Get full data of selected book
        
        Returns:
            Tuple of (id, title, author, year, genre) or None
        """
        selected = self.books_table.focus()
        if not selected:
            selected_items = self.books_table.selection()
            if selected_items:
                selected = selected_items[0]
            else:
                return None
        
        values = self.books_table.item(selected, "values")
        if values:
            return values
        return None
    
    def display_books(self, books: List[Tuple]):
        """
        Display books in the table
        
        Args:
            books: List of book tuples (id, title, author, year, genre)
        """
        # Clear existing items
        for item in self.books_table.get_children():
            self.books_table.delete(item)
        
        # Add books
        for book in books:
            # Convert None to empty string for display
            display_values = tuple(
                "" if value is None else value for value in book
            )
            self.books_table.insert("", "end", values=display_values)
    
    def set_status(self, message: str):
        """
        Update status bar
        
        Args:
            message: Status message
        """
        self.status_label.configure(text=message)
    
    # === Dialog Methods ===
    
    def show_error(self, message: str):
        """Display error message"""
        messagebox.showerror("Error", message, parent=self.root)
    
    def show_success(self, message: str):
        """Display success message"""
        messagebox.showinfo("Success", message, parent=self.root)
    
    def show_warning(self, message: str):
        """Display warning message"""
        messagebox.showwarning("Warning", message, parent=self.root)
    
    def confirm_action(self, title: str, message: str) -> bool:
        """
        Ask for confirmation
        
        Args:
            title: Dialog title
            message: Confirmation message
            
        Returns:
            True if user confirmed, False otherwise
        """
        return messagebox.askyesno(title, message, parent=self.root)