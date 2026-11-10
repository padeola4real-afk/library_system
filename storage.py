import json
import os
from datetime import datetime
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


        member_numbers = []
        for member_data in data["members"]:
            member = Member(member_data["name"], member_data["member_id"])
            member_numbers.append(int(member.member_id[1:]))
            if member.member_id in library.members:
                raise CorruptedStorageError("Duplicate member ID detected")
            library.members[member.member_id] = member

        last_id = data["last_issued_member_number"]
        if type(last_id) is not int:
            raise CorruptedStorageError("Member ID tracker must be an integer")
        if last_id < 0:
            raise CorruptedStorageError("Negative ID Tracker found")
        if last_id < max(member_numbers, default=0):
            raise CorruptedStorageError("Inconsistent Last Issued Member Number")
            
        library.last_issued_member_number = last_id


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
    file_path = "data/library.json"
    temp_path = "data/temp_library.tmp"

    try:
        os.makedirs("data", exist_ok=True)
        with open(temp_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        os.replace(temp_path, file_path)
        print("\nSaved\n")

    except PermissionError as error:
        raise StorageError(f"Failed to save data into {file_path}: {error}") from error
    except Exception as error:
        raise StorageError(f"Save action could not be completed: {error}") from error
    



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


def backup_corrupted_file(file_path="data/library.json"):

    timestamped  = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
    directory = os.path.dirname(file_path)
    filename, extension = os.path.splitext(os.path.basename(file_path))
    new_filename = f"{filename}.corrupted-{timestamped}{extension}"
    new_file_path = os.path.join(directory, new_filename)

    if os.path.exists(new_file_path):
        raise StorageError("Back Destination already Exist")

    try:
        os.rename(file_path, new_file_path)
        return new_file_path
    
    except FileNotFoundError as error:
        raise StorageError("Original file doesn't exist") from error
    except PermissionError as error:
        raise StorageError("Insufficient permission to rename the file") from error
    except FileExistsError as error:
        raise StorageError("Destination already exists on platforms that prohibit replacement.") from error
    except OSError as error:
        raise StorageError("File System Related Error") from error







