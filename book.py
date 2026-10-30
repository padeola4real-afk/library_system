from exceptions import LibraryError


class Book:
    def __init__(self, title, author,isbn):
        if not self.is_valid_book(title, author, isbn):
            raise LibraryError("Book can not contain an empty attribute")
        
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True 
        self.borrower_id = None

    @staticmethod
    def is_valid_book(title, author, isbn):

        return all(
            isinstance(value, str) and value.strip()
            for value in (title, author, isbn)
        )
    

    def borrow_book(self, borrower_id):
        if not self.available:
            raise LibraryError(f"Book titled [{self.title}] is not available")

        if not isinstance(borrower_id, str) or not borrower_id.strip():
            raise LibraryError("Provide a valid Borrower ID")

        borrower_id = borrower_id.strip()
        self.available = False
        self.borrower_id = borrower_id
        return f"Book titled [{self.title}] successfully borrowed"


    def return_book(self, returner_id):
        if self.available:
            raise LibraryError("Can not return a book that was not borrow")

        if not isinstance(returner_id, str) or not returner_id.strip():
            raise LibraryError("Provide a valid ID")

        if self.borrower_id != returner_id.strip():
            raise LibraryError("Book can only be return by borrower")

        self.borrower_id = None
        self.available = True
        return f"Book titled [{self.title}] successfully returned"
