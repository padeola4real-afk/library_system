from exceptions import LibraryError
from book import Book


class Member:
    def __init__(self, name, member_id):
        if not self.is_valid_member(name, member_id):
            raise LibraryError("ACTION REJECTED! Provide a valid member attribute")
        
        self.name = name.strip()
        self.member_id = member_id.strip()
        self.borrowed_books = []

    @staticmethod
    def is_valid_member(name, member_id):
        if not isinstance(name, str):
            return False

        if not isinstance(member_id, str):
            return False

        name = name.strip()
        allowed_separators = {" ", "-", "'", "`"}

        return (
           any(char.isalpha() for char in name)
           and all(char.isalpha() or char in allowed_separators
                for char in name    
            )
        )

    def add_borrowed_book(self, book):

        if not isinstance(book, Book):
            raise LibraryError("ACTION REJECTED! The supplied item is not a book Object")
        
        if book.available:
            raise LibraryError("ACTION REJECTED! This book was not borrow at all")

        if self.member_id != book.borrower_id:
            raise LibraryError("ACTION REJECTED! This book was not borrowed by this member")

        for b in self.borrowed_books:
            if b.isbn == book.isbn:
                raise  LibraryError("ACTION REJECTED! This book is already recorded in this member collection")

        self.borrowed_books.append(book)
        return "Book successfully added to borrowed collection"


    def remove_borrowed_book(self, book):
        if not isinstance(book, Book):
            raise LibraryError("ACTION REJECTED! The supplied item is not a book Object")

        for stored_book in self.borrowed_books:
            if stored_book.isbn == book.isbn:
                if not stored_book.available or stored_book.borrower_id is not None:
                    raise LibraryError("ACTION REJECTED! Book can only be removed from borrowed collection if its returned")
                
                self.borrowed_books.remove(stored_book)
                return f"ACTION SUCCESSFUL! Book removed from member collection"

        raise LibraryError("ACTION REJECTED! This book is not in this member borrowed collection")
