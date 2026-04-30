import sqlite3
from typing import List, Dict, Optional, Tuple

class BookModel:
    """
    Model: Handles all database operations and business logic for books
    No GUI code here - just pure data management
    """
    
    def __init__(self, db_name: str = 'library.db'):
        self.db_name = db_name
        self._init_database()
    
    def _init_database(self):
        """Initialize database schema"""
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS books (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    author TEXT NOT NULL,
                    year INTEGER,
                    genre TEXT
                )
            ''')
            conn.commit()
    
    def add_book(self, title: str, author: str, year: str = None, 
                 genre: str = None) -> int:
        """
        Add a new book to the database
        
        Args:
            title: Book title
            author: Book author
            year: Publication year (optional)
            genre: Book genre (optional)
            
        Returns:
            ID of newly created book
            
        Raises:
            ValueError: If validation fails
        """
        # Business Logic: Validation
        if not title or not title.strip():
            raise ValueError("Title is required")
        
        if not author or not author.strip():
            raise ValueError("Author is required")
        
        # Validate year if provided
        year_value = None
        if year and year.strip():
            try:
                year_value = int(year)
                if year_value < 0 or year_value > 9999:
                    raise ValueError("Year must be between 0 and 9999")
            except ValueError:
                raise ValueError("Year must be a valid number")
        
        # Database Operation
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO books (title, author, year, genre)
                VALUES (?, ?, ?, ?)
            ''', (title.strip(), author.strip(), year_value, 
                  genre.strip() if genre else None))
            return cursor.lastrowid
    
    def get_all_books(self) -> List[Tuple]:
        """
        Retrieve all books from the database
        
        Returns:
            List of tuples: (id, title, author, year, genre)
        """
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM books ORDER BY title')
            return cursor.fetchall()
    
    def get_book_by_id(self, book_id: int) -> Optional[Tuple]:
        """
        Retrieve a single book by ID
        
        Args:
            book_id: Book ID
            
        Returns:
            Tuple: (id, title, author, year, genre) or None if not found
        """
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM books WHERE id = ?', (book_id,))
            return cursor.fetchone()
    
    def update_book(self, book_id: int, title: str, author: str, 
                   year: str = None, genre: str = None) -> bool:
        """
        Update an existing book
        Save data to database after: 
        Args:
            book_id: Book ID to update
            title: New title
            author: New author
            year: New year (optional)
            genre: New genre (optional)
            
        Returns:
            True if book was updated, False if not found
            
        Raises:
            ValueError: If validation fails
        """
        # Validation
        if not title or not title.strip():
            raise ValueError("Title is required")
        
        if not author or not author.strip():
            raise ValueError("Author is required")
        
        # Validate year if provided
        year_value = None
        if year and year.strip():
            try:
                year_value = int(year)
                if year_value < 0 or year_value > 9999:
                    raise ValueError("Year must be between 0 and 9999")
            except ValueError:
                raise ValueError("Year must be a valid number")
        
        # Database Operation
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE books 
                SET title = ?, author = ?, year = ?, genre = ?
                WHERE id = ?
            ''', (title.strip(), author.strip(), year_value, 
                  genre.strip() if genre else None, book_id))
            return cursor.rowcount > 0
    
    def delete_book(self, book_id: int) -> Tuple[bool, str]:
        """
        Delete a book by ID
        
        Args:
            book_id: Book ID to delete
            
        Returns:
            Tuple of (success: bool, title: str)
        """
        # Get book title first for confirmation message
        book = self.get_book_by_id(book_id)
        if not book:
            return False, ""
        
        title = book[1]  # Title is at index 1
        
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM books WHERE id = ?', (book_id,))
            success = cursor.rowcount > 0
        
        return success, title
    
    def search_books(self, search_term: str) -> List[Tuple]:
        """
        Search books by title, author, or genre
        
        Args:
            search_term: Search term
            
        Returns:
            List of matching books
        """
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT * FROM books 
                WHERE title LIKE ? OR author LIKE ? OR genre LIKE ?
                ORDER BY title
            ''', (f'%{search_term}%', f'%{search_term}%', f'%{search_term}%'))
            return cursor.fetchall()
    
    def get_statistics(self) -> Dict:
        """
        Get database statistics
        
        Returns:
            Dictionary with statistics
        """
        with sqlite3.connect(self.db_name) as conn:
            cursor = conn.cursor()
            
            # Total books
            cursor.execute('SELECT COUNT(*) FROM books')
            total = cursor.fetchone()[0]
            
            # Books by genre
            cursor.execute('''
                SELECT genre, COUNT(*) as count 
                FROM books 
                WHERE genre IS NOT NULL AND genre != ''
                GROUP BY genre
                ORDER BY count DESC
            ''')
            by_genre = dict(cursor.fetchall())
            
            # Total authors
            cursor.execute('SELECT COUNT(DISTINCT author) FROM books')
            total_authors = cursor.fetchone()[0]
            
            return {
                'total_books': total,
                'by_genre': by_genre,
                'total_authors': total_authors
            }