from exceptions import LibraryError
from book import Book
from member import Member
from loan import Loan
# from storage import save_library



class Library:
    """	Initializes the book and member dictionaries and the member ID tracker."""

    def __init__(self):
        self.books = {}
        self.members = {}
        self.loans = {}
        self.last_issued_member_number = 0


    def add_book(self, book):
        """Registers a book, rejects duplicate ISBNs, and returns a success message."""

        if not isinstance(book, Book):
            raise LibraryError("ACTION REJECTED! The supplied item is not a book Object")

        if book.isbn in self.books:
            raise LibraryError("ACTION REJECTED! Book already exist")
        self.books[book.isbn] = book
        return "Book successfully added to library collection"
    

    def remove_book(self, book):
        """	Removes a registered book only after it has been returned, return success message."""

        if not isinstance(book, Book):
            raise LibraryError("ACTION REJECTED! The supplied item is not a book Object")

        if book.isbn not in self.books:
            raise LibraryError("ACTION REJECTED! Book not exist in collection")

        if not self.books[book.isbn].available or self.books[book.isbn].borrower_id is not None:
            raise LibraryError("ACTION REJECTED! Book in use")

        del self.books[book.isbn]
        return "Book successfully removed from collection"



    def search_book(self, isbn_id):
        """	Retrieves the registered Book object using its ISBN, Raises Library error if book is not found."""
        if isbn_id in self.books:
            return self.books[isbn_id]

        raise LibraryError("Book not found")



    def generate_member_id(self):
        """Generates the next candidate member ID and return the ID."""
        id_num = self.last_issued_member_number + 1
        return f"M{id_num:03d}"



    def register_member(self, name):
        """Creates and registers a member, advances the ID tracker, and returns the Member object."""
        member_id = self.generate_member_id()
        member = Member(name, member_id)
        self.members[member_id] = member
        self.last_issuM001ed_member_number += 1
        return member


    def search_member(self, member_id):
        """Retrieves the registered Member object using its ID, raise error if not found."""
        if member_id in self.members:
            return self.members[member_id]

        raise LibraryError("Member not found")



    def borrow_book(self, isbn, member_id):
        """	Coordinates borrowing and prevents duplicate records for the same member, return success message."""
        book = self.search_book(isbn)
        borrower = self.search_member(member_id)

        for stored_book in borrower.borrowed_books:
            if stored_book.isbn == isbn:
                raise LibraryError(f"Book titled [{stored_book.title}] already borrowed by this member")
            
        loan_transact = Loan(book.isbn, borrower.member_id)
        book.borrow_book(member_id)
        borrower.add_borrowed_book(book)
        self.loans[isbn] = loan_transact
        return f"[{book.title}] successfully borrowed by [{borrower.name}]"



    def return_book(self, isbn, member_id):
        """Coordinates the return and removes the book from the member's collection, return success message."""
        book = self.search_book(isbn)
        returner = self.search_member(member_id)

        if not any(
            stored_book.isbn == isbn
            for stored_book in returner.borrowed_books
        ):
            raise LibraryError("ACTION REJECTED! This book is not recorded in the member borrowed collection")

        loan = self.loans.get(book.isbn)
        if loan is None:
            raise LibraryError("ACTION REJECTED! No Active loan record found")

        if loan.member_id != returner.member_id:
            raise LibraryError("ACTION REJECTED! This loan belong to another member")
        
        book.return_book(member_id)
        returner.remove_borrowed_book(book)
        self.loans.pop(book.isbn)
        return f"[{book.title}] successfully returned by [{returner.name}]"


    def remove_member(self, member_id):
        """	Removes a registered member only when they have no outstanding book."""

        if member_id not in self.members:
            raise LibraryError("ACTION REJECTED! Not a registered member")

        if self.members[member_id].borrowed_books:
            raise LibraryError("ACTION REJECTED! Member still hold library possession")

        removed_member = self.members.pop(member_id)
        return f"[{removed_member.name}] was successfully de-registered"


    def search_books(self, title=None, author=None):
        if not title and not author:
            raise LibraryError("ACTION REJECTED! Search Keyword must be provided" )

        found_items = []

        for stored_book in self.books.values():
           title_matches = not title or title.lower() in stored_book.title.lower()
           author_matches = not author or author.lower() in stored_book.author.lower()

           if title_matches and author_matches:
               found_items.append(stored_book)

        return found_items
 

