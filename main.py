from library import Library
from book import Book
from exceptions import LibraryError
import time

def main():

    library = Library()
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
        match user_action:
            case "1":
                header_printer("REGISTER A BOOK TO LIBRARY")
                book = create_book()
                if book:
                    print("Registering book to Library.......\n")
                    try:
                        print(library.add_book(book))
                        print()
                    except LibraryError as error:
                        print(error + "\n")

            case "2":
                header_printer("REMOVE A BOOK FROM LIBRARY")
                isbn = get_input("Enter ISBN ID of book to be removed:   ")
                try:
                    to_remove = library.search_book(isbn)
                    print("Removing.......\n")
                    time.sleep(1)
                    print(library.remove_book(to_remove))
                except LibraryError as error:
                    print(error)



            case "3":
                header_printer("Search Books")
                search_book_menu(library)

            case "4":
                print("Searching book by author/title.....")

            case "5":
                print("Member Registration in progress.....")

            case "6":
                print("De-registering member......")

            case "7":
                print("Searching member......")

            case "8":
                print("Borrowing in progress....")

            case "9":
                print("Processing return......")

            case "0":
                print("Exiting Application........")
                break

        try_again = get_input("Would you like to perform another transaction? [y / n]:  ", ["y", "n"])
        if try_again == "n":
            break

    print("Thank you for using our Library Management System!\nGoodbye")



def search_book_menu(library):
    while True:
        print("Select an action by Entering its corresponding displayed number")
        print("""

                [1]. Search By Author         [2]. Search By Title
                [3]. Search by ISBN ID        [4]. Title and Author
                [0]. Exit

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
                    author_name = get_input("Enter Author Name":   )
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
    try:
        book = Book(title, author, isbn)
        return book
    except LibraryError as error:
        print(error)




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
