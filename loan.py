from exceptions import LibraryError

class Loan:
    def __init__(self, book_isbn, member_id):
        if not self.is_valid_loan(book_isbn, member_id):
            raise LibraryError("ACTION REJECTED! Provide a Valid Loan Attribute")
        
        self.book_isbn = book_isbn.strip()
        self.member_id = member_id.strip()

    @staticmethod
    def is_valid_loan(book_isbn, member_id):
        return all(
           isinstance(value, str) and value.strip()
           for value in (book_isbn, member_id)
        )