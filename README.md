# LIBRARY MANAGEMENT SYSTEM
- A Command Line Library Management system built with python. It manages book member and loan activities, while persisting the library data in JSON
file, so that records can be restored between application run.

## FEATURES

### BOOKS MANAGEMENT

- Register Books to Library
- Remove Books from Library
- Search for Books
- View Available Books
- View Borrowed Books

### MEMBER MANAGEMENT

- Register Member
- Remove Member
- Search member 

### LOAN MANAGEMENT

- Lend books to register Member 
- Record returned Book
- Track which Member has borrowed each Book

###  DATA STORAGE

- Library records are stored in data/library.json
- Auto load saved data when the application initialize
- changes are automatically saved after each successful operation that modifies library data
- **stored structure include:**

```
{
  "last_issued_member_number": 0,
  "books": [
    {
      "title": "Example Book",
      "author": "Example Author",
      "isbn": "0000000000"
    }
  ],
  "members": [
    {
      "name": "Example Member",
      "member_id": 1
    }
  ],
  "loans": [
    {
      "book_isbn": "0000000000",
      "member_id": 1
    }
  ]
}
```

### PROJECT STRUCTURE

```
Library_Management_system/
|---- main.py
|---- books.py
|---- members.py
|---- library.py
|---- loan.py
|---- exceptions.py
|---- storage.py
|---- readme.md
|---- data/
        |---- library.json
```

### MODULE RESPONSIBILITY

| File/Directory | Responsibility
|--- | ---|
| main.py       | Coordinate Menu Page and application flow|
| books.py      | Defines Books class|
| member.py     | members class|
| library.py    | Defines the library class and the operation for managing books, members and loan|
| loan.py       | Defines Loan class| 
| Exceptions.py | Contains customized application exceptions|
| storage.py    | Handle saving and loading of application data|
| readme.md     | Contains information about the app|
| data/         | Stores library persisted data (Actual file(library.json and back up file if storage error occur))|

## GETTING STARTED 

### REQUIREMENTS 

- Python 3.10 or later (uses the match/case statement)

### RUNNING THE APP
- Navigate to the project directory and execute  
- `python main.py` 

***ALTERNATIVELY**
-  `python3 main.py`

### USAGE

- When you run the app, you will see a Menu like this
```
======================================================================================================================================================
                                                        WELCOME TO LIBRARY MANAGEMENT SYSTEM!
======================================================================================================================================================
Select an action by Entering its corresponding displayed number

                                        HOME MENU

                    [1]. Register a Book                  [2]. Remove a Book
                    [3]. Search Books                     [4]. Register a member
                    [5]. Remove a Member                  [6]. Search for a Member by ID
                    [7]. Borrow a Book                    [8]. Return a Book
                    [0]. Exit


Enter selected option: 
```
Choose an action by entering it's number, after each action, you will be asked `Would you like to perform another transaction? [y / n]:  `. Your data is saved automatically after each action, so nothing is lost if application close unexpectedly.

### FUTURE IMPROVEMENT 

**Potential features and enhancements for future versions:**

- **Borrowing Date and Time**: Record when a book is borrowed and returned.
- **Database Integration**: Replace or complement JSON storage with a database.
- **Borrowing History**: Maintain a history of borrowing and returning activities.
- **Dynamic Storage Path**: Allow users to configure the application's storage location.
- **Concurrent Operations**: Support multiple users or processes accessing and modifying library data safely.



