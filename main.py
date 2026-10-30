from library import Library
from book import Book
from exceptions import LibraryError

def main():

    library = Library()
    header_printer("WELCOME TO LIBRARY MANAGEMENT SYSTEM!")
    while True:

        print("Select an action by Entering its corresponding displayed number")
        print("""
                                        HOME MENU

                    [1]. Register a Book                  [2]. Remove a Book
                    [3]. Search for a Book by ISBN        [4]. Search books by title or author
                    [5]. Register a member                [6]. Remove a Member
                    [7]. Search for a Member by ID        [8]. Borrow a Book
                    [9]. Return a Book                    [0]. Exit

            """)

        user_action = get_input("Enter selected option: ", ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"])
        match user_action:
            case "1":
                book = create_book()
                if book:
                    print("Registering book to Library.......\n")
                    try:
                        print(library.add_book(book))
                        print()
                    except LibraryError as error:
                        print(error + "\n")
    
                

            case "2":
                print("Book removal selected")

            case "3":
                print("Searching for book......")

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
            

def create_book():
    title = get_input("Enter book title:    ")
    author = get_input("Enter author name:  ")
    isbn = get_input("Enter ISBN number number: ")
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
