from model import BookModel
from view import BookView

class BookController:
    """
    Controller: Coordinates between Model and View
    Handles user input and updates both Model and View
    """
    
    def __init__(self, model: BookModel, view: BookView):
        self.model = model
        self.view = view
        
        # Connect View callbacks to Controller methods
        self.view.on_add_book = self.add_book
        self.view.on_update_book = self.update_book
        self.view.on_delete_book = self.delete_book
        self.view.on_clear_fields = self.clear_fields
        self.view.on_refresh = self.refresh_books
        self.view.on_search = self.search_books
        self.view.on_book_select = self.on_book_select
        
        # Initial load
        self.refresh_books()
    
    def add_book(self):
        """Handle adding a new book"""
        try:
            # Get data from View
            data = self.view.get_form_data()
            
            # Call Model to add book
            book_id = self.model.add_book(
                title=data['title'],
                author=data['author'],
                year=data['year'],
                genre=data['genre']
            )
            
            # Update View
            self.view.show_success(f"Book added successfully! (ID: {book_id})")
            self.view.clear_form()
            self.refresh_books()
            
        except ValueError as e:
            self.view.show_error(str(e))
        except Exception as e:
            self.view.show_error(f"Unexpected error: {e}")
    
    def update_book(self):
        """Handle updating an existing book"""
        try:
            # Get selected book ID
            book_id = self.view.get_selected_book_id()
            if not book_id:
                self.view.show_error("No book selected. Please select a book to update.")
                return
            
            # Get data from View
            data = self.view.get_form_data()
            
            # Call Model to update book
            success = self.model.update_book(
                book_id=book_id,
                title=data['title'],
                author=data['author'],
                year=data['year'],
                genre=data['genre']
            )
            
            if success:
                self.view.show_success("Book updated successfully!")
                self.view.clear_form()
                self.refresh_books()
            else:
                self.view.show_error("Book not found.")
            
        except ValueError as e:
            self.view.show_error(str(e))
        except Exception as e:
            self.view.show_error(f"Unexpected error: {e}")
    
    def delete_book(self):
        """Handle deleting a book"""
        try:
            # Get selected book data
            book_data = self.view.get_selected_book_data()
            if not book_data:
                self.view.show_warning("No book selected. Please select a book to delete.")
                return
            
            book_id = int(book_data[0])
            book_title = book_data[1]
            
            # Confirm deletion
            if not self.view.confirm_action(
                "Confirm Delete",
                f"Are you sure you want to delete '{book_title}' (ID: {book_id})?"
            ):
                return
            
            # Call Model to delete book
            success, title = self.model.delete_book(book_id)
            
            if success:
                self.view.show_success(f"Book '{title}' deleted successfully!")
                self.view.clear_form()
                self.refresh_books()
            else:
                self.view.show_error("Book not found.")
            
        except Exception as e:
            self.view.show_error(f"Error deleting book: {e}")
    
    def search_books(self):
        """Handle searching books"""
        try:
            search_term = self.view.get_search_term()
            
            if not search_term or not search_term.strip():
                self.view.show_warning("Please enter a search term.")
                return
            
            # Call Model to search
            books = self.model.search_books(search_term)
            
            # Update View
            self.view.display_books(books)
            self.view.set_status(f"Found {len(books)} book(s) matching '{search_term}'")
            
        except Exception as e:
            self.view.show_error(f"Search error: {e}")
    
    def refresh_books(self):
        """Refresh the book list"""
        try:
            # Call Model to get all books
            books = self.model.get_all_books()
            
            # Update View
            self.view.display_books(books)
            
            # Update statistics in status bar
            stats = self.model.get_statistics()
            self.view.set_status(
                f"Total Books: {stats['total_books']} | "
                f"Authors: {stats['total_authors']}"
            )
            
            # Clear search field
            self.view.clear_search()
            
        except Exception as e:
            self.view.show_error(f"Error loading books: {e}")
    
    def clear_fields(self):
        """Clear the input form"""
        self.view.clear_form()
    
    def on_book_select(self):
        """Handle book selection in table"""
        try:
            book_data = self.view.get_selected_book_data()
            if not book_data:
                return
            
            # book_data is (id, title, author, year, genre)
            self.view.set_form_data(
                title=book_data[1] if book_data[1] else "",
                author=book_data[2] if book_data[2] else "",
                year=str(book_data[3]) if book_data[3] else "",
                genre=book_data[4] if book_data[4] else ""
            )
            
        except Exception as e:
            # Silent fail for selection errors
            pass