import json
import os
from library import Library
from book import Book
from member import Member
from exceptions import LibraryError, StorageError, CorruptedStorageError




def load_library():
    file_path = "data/library.json"
    try:
        with open(file_path, "r", encoding="utf-8") as file:
                stored_data = json.load(file)

    except FileNotFoundError:
        return Library()
    except json.JSONDecodeError as error:
        raise CorruptedStorageError("Invalid JSON syntax") from error
    except UnicodeDecodeError as error:
        raise CorruptedStorageError("File isn't valid UTF-8 text") from error
    except PermissionError as error:
        raise StorageError("Application cannot access the file") from error
    except OSError as error:
        raise StorageError("Filesystem operation failed") from error

    return library_from_data(stored_data)



def library_from_data(data):
    library = Library()
    try:
        for book_data in data["books"]:
            book = Book(book_data["title"], book_data["author"], book_data["isbn"])
            library.add_book(book)

        for member_data in data["members"]:
            member = Member(member_data["name"], member_data["member_id"])
            if member.member_id in library.members:
                raise CorruptedStorageError("Duplicate member ID detected")
            library.members[member.member_id] = member
            last_id = int(data["last_issued_member_number"])
            if last_id < 1:
                raise CorruptedStorageError("Negative ID Tracker found")
            
        library.last_issued_member_number = data["last_issued_member_number"]

        for loan_data in data["loans"]:
            book_isbn = loan_data["book_isbn"]
            member_id = loan_data["member_id"]
            library.borrow_book(book_isbn, member_id)
        return library

    except KeyError as error:
        raise CorruptedStorageError("Required field missing") from error
    except TypeError as error:
        raise CorruptedStorageError("Unexpected data type") from error
    except LibraryError as error:
        raise CorruptedStorageError("Invalid Library data attributes") from error
    except ValueError as error:
        raise CorruptedStorageError("Invalid stored value") from error

       

def save_library(library):
    data = library_to_data(library)
    os.makedirs("data", exist_ok=True)
    file_path = "data/library.json"

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print("\nSaved\n")

def library_to_data(library):

    books_data = [{"title" : book.title, "author" : book.author, "isbn" : book.isbn} for book in library.books.values()]
    members_data = [{"name" : member.name, "member_id" : member.member_id } for member in library.members.values()]
    loans_data = [{"book_isbn" : loan.book_isbn, "member_id" : loan.member_id} for loan in library.loans.values()]

    return {
        "last_issued_member_number" : library.last_issued_member_number,
        "books" : books_data,
        "members" : members_data,
        "loans" : loans_data
    }






