import time
import os
from datetime import datetime
from book import Book
from library import Library
from exceptions import LibraryError, StorageError, CorruptedStorageError
from storage import save_library, load_library

def main():

    library = initialize_library()
    if library is None:
        print("EXiting.........")
        return
    
    header_printer("WELCOME TO LIBRARY MANAGEMENT SYSTEM!")
    while True:

        print("Select an action by Entering its corresponding displayed number")
        print("""
                                        HOME MENU

                    [1]. Register a Book                  [2]. Remove a Book
                    [3]. Search Books                     [4]. Register a member
                    [5]. Remove a Member                  [6]. Search for a Member by ID
                    [7]. Borrow a Book                    [8]. Return a Book
                    [0]. Exit

            """)

        user_action = get_input("Enter selected option: ", ["1", "2", "3", "4", "5", "6", "7", "8", "0"])
        try:
            match user_action:
                case "1":
                    header_printer("REGISTER A BOOK TO LIBRARY")
                    book = create_book()
                    print("Registering book to Library.......\n")
                    print(library.add_book(book))
                    print()

                case "2":
                    header_printer("REMOVE A BOOK FROM LIBRARY")
                    isbn = get_input("Enter ISBN ID of book to be removed:   ")
                    to_remove = library.search_book(isbn)
                    print("Removing.......\n")
                    time.sleep(1)
                    print(library.remove_book(to_remove))
                 

                case "3":
                    header_printer("Search Books")
                    search_book_menu(library)
                    continue

                case "4":
                    header_printer("REGISTER MEMBER")
                    name = get_input("Enter Your Name:  ")
                    member = library.register_member(name)
                    print(f"{member.name} successfully registered\nYour ID: [{member.member_id}]\n")

                case "5":
                    header_printer("DE-REGISTER MEMBER")
                    member = get_input("Enter Member ID to be Removed: ")
                    print(library.remove_member(member))

                case "6":
                    header_printer("SEARCH FOR A MEMBER BY ID")
                    member_id = get_input("Enter Member ID:    ")
                    member = library.search_member(member_id)

                    print(f"{'Member ID':<20} | {'Name':<20} | {'Borrowed Book':<30}")
                    print("-" * 76)

                    if not member.borrowed_books:
                        print(f"{member.member_id:<20} | {member.name:<20} | {'No Borrowed Book':<30}")

                    else:
                        for book in member.borrowed_books:
                            print(f"{member.member_id:<20} | {member.name:<20} | {book.title:<30}")
                    print()

                case "7":
                    header_printer("BORROW A BOOK")
                    isbn = get_input("Enter Book ISBN:    ")
                    member_id = get_input("Enter Your ID:   ")
                    print(library.borrow_book(isbn=isbn, member_id=member_id))

                case "8":
                    header_printer("RETURN BORROWED BOOK")
                    isbn = get_input("Enter Book ISBN:  ")
                    member_id = get_input("Enter Your ID:   ")
                    print(library.return_book(isbn=isbn, member_id=member_id))

                case "0":
                    print("Exiting Application........")
                    break

            if user_action in ["1", "2", "4", "5", "7", "8"]:
                save_library(library)
                        
        except LibraryError as error: 
            print(f"\n{error}\n")
        except StorageError as error:
            print(f"\nYour transaction was successful, but the changes could not be saved.{error}\n")
            print("Your changes may be lost when the application closes.\n")

            choice = get_input("Would you Like to Exit the app: [y / n]", ["y", "n"])
            if choice == "y":
                break
            else :
                continue

        

        try_again = get_input("Would you like to perform another transaction? [y / n]:  ", ["y", "n"])
        if try_again == "n":
            break

    print("Thank you for using our Library Management System!\nGoodbye")


def initialize_library():
    try:
        library = load_library()
        return library

    except CorruptedStorageError as error:
        print(error)
        print("""

                [1]. Continue with a New Empty Library
                [0]. Exit

            """)
        user_action = get_input("Enter Selected Option: ", ["1", "0"])
        if user_action == "0":
            return None
        
        try:
            file_path = backup_corrupted_file()
            print(f"The corrupted data has been preserved in {file_path}")
            return Library()
        except StorageError as error:
            print(error)
            return None
    except StorageError as error:
        print(f"Recovery could not be completed: {error}")
        return None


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



def search_book_menu(library):
    while True:
        print("Select an action by Entering its corresponding displayed number")
        print("""

                [1]. Search By Author         [2]. Search By Title
                [3]. Search by ISBN ID        [4]. Title and Author
                [0]. Return to Home Menu

            """)
        
        user_action = get_input("Enter selected Option:  ", ["1", "2", "3", "4", "0"])
        if user_action == "0":
            print("Returning to Home Menu.......")
            return
        try:
            match user_action:
                case "1":
                    author_name = get_input("Enter author name: ")
                    results = library.search_books(author=author_name)

                case "2":
                    book_title = get_input("Enter Book Title:   ")
                    results = library.search_books(title=book_title)

                case "3":
                    isbn = get_input("Enter Book ISBN:   ")
                    results = [library.search_book(isbn)]

                case "4":
                    book_title = get_input("Enter Book Title:   ")
                    author_name = get_input("Enter Author Name:"   )
                    results = library.search_books(title=book_title, author=author_name)
        except LibraryError as error:
            print(f"\n{error}\n")
            continue

        display_books(results)
        try_again = get_input("Perform another search? [y/n]:    ", ["y", "n"])
        if try_again == "n":
            return


def display_books(books):
    if not books:
        print("\nNo matching books found.\n")
        return
    
    print(f"\n{'S/N':<5} | {'AUTHOR':<25} | {'TITLE':<30}")
    print("-" * 67)

    for index, book in enumerate(books, start=1):
        print(f"{index:<5} | {book.author:<25} | {book.title:<30}")

    print()



def create_book():
    title = get_input("Enter book title:    ")
    author = get_input("Enter author name:  ")
    isbn = get_input("Enter ISBN number: ")
    print("Creating book........\n")
    book = Book(title, author, isbn)
    return book


def header_printer(text):
    width = 150
    print("=" * width)
    print(text.center(width))
    print("=" * 150)


def get_input(text, valid_options=None):

    while True:
        user_input = input(text).strip()
        if not user_input:
            print("Input field can not be empty")
            continue

        if valid_options is None:
            print()
            return user_input

        if user_input in valid_options:
            print()
            return user_input
        print("Invalid Option! Choose Again")


if __name__ == "__main__":
    main()
