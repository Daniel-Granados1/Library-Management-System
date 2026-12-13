# Library-Management-System
Project of  a library management system developed in Python

Purpose:
The purpose of this project is to demonstrate an understanding and implementation of the concepts from the PYTHON PROGRAMMING B100 block. The concepts implemented are classes and objects with meaningful attributes and methods; control structures using loops and conditional statements; and data handling. Modules and packages were also used for better organization, and the code follows the PEP 8 style guide.

Instructions for installation and execution
Requirements:
- Python version 3.14.3
- Visual Studio Code or another Python-compatible code editor
- A terminal or command prompt

Installation:

1.- Download or copy the project folder to your computer

2.- Open Visual Studio Code or your code editor of preference

3.- Verify that all five Python files (.py) are located in the same directory

4.- Download or copy the JSON file; this file has the information about the examples.
Execution: 

1.- Open the integrated terminal in Visual Studio Code

2.- Navigate to the project directory if it is necessary

3.- Execute the following command: python main.py 

4.- The Library Management System menu will appear in the terminal

5.- Enter a number from 1-9 or follow the instructions displayed in the terminal 

The library management system automatically creates a file named "library_data.json" when information is saved for the first time.
This JSON file will store:
- Registered books and their availability status
- Registered library members
- Borrowing transactions and their dates

Example usage

Example 1: Adding a Book

Select option 1 and follow the instructions that appear in the terminal, as shown below. First, enter the book's ISBN (International Standard Book Number), title, and author.

<img width="250" height="277" alt="Captura de pantalla 2026-12-13 200038" src="https://github.com/user-attachments/assets/fc91635a-ce25-49db-b93c-098d760f0a03" /> <img width="262" height="300" alt="Captura de pantalla 2026-12-13 200104" src="https://github.com/user-attachments/assets/d665c4ad-0864-4633-8e82-f1d799f70ee7" /> <img width="470" height="343" alt="Captura de pantalla 2026-12-13 200303" src="https://github.com/user-attachments/assets/d0d6a8bd-3ddd-4545-9017-f8791eafba1e" />



Example 2: Registering a Member

Select option 2 and enter the member's name, which can be either just the first name or the full name. The member must also be given an ID.

Example 3: Borrowing a Book

Borrowing a book In this case, select option 3 and follow the instructions in the terminal. A limit of 3 books per member has been set; if a member tries to borrow a 4th book, a message will appear in the terminal.

Example 4: Returning a Book with an incorrect ID

In this case, we select option 4, but suppose the user makes a mistake and types a different ID. The program will indicate that there is no loan for that book under that ID, so the correct ID must be entered.

<img width="684" height="171" alt="imagen" src="https://github.com/user-attachments/assets/29897696-58fd-442a-9422-c409224f436d" />

Example 5: Returning a Book with a correct ID

Once the correct details for the return are entered, a message will be displayed confirming that it has been completed, along with the number of days the book was on loan.

<img width="684" height="171" alt="imagen" src="https://github.com/user-attachments/assets/3472d356-181f-4fe9-9df6-4dd1f72a776f" />

Example 6: Searching Books

select option 5. A book can be searched for by its ISBN, title, or author. In this example, we can see that the book Dune is currently on loan.

- First, try inserting "Dune" in the terminal; the ISBN, author and status will appear.
- Second, try inserting "J.K. Rowling" int the terminal; the ISBN, author and status will apper.

Example 7: Listing books 

Here, we just want to check which books we have, so we select option 6, which displays the complete information: ISBN, title, author, and status

Example 8: Listing members

Members To check which members we have, select option 7, and a list of them will be displayed.

Example 9: Listing loans 

To check which loans exist, select option 7, and a list of them will be displayed.

<img width="800" height="133" alt="imagen" src="https://github.com/user-attachments/assets/9e8b9657-5cc4-4804-a597-dee2c8ac9837" />

List of key features and files

Key Features

1.- Book management: 

- Add new book using their ISBN (International Standard Book Number)
- Prevent duplications
- Display all registerd books
- Check availability

2.- Member management:

- Register new library members
- Assign an identification number to each member
- Display the registered members

3.- Borrowing management:

- Allow registered members to borrow available books
- Generate a unique loan ID for each transaction
- Limit borrowing to a maximum of three active loans per member
- Prevent borrowing books that are already unavailable

4.- Book returns:

- Register book returns
- Update book availability
- Record the return date
- Calculate the number of days a book was borrowed

5.- Book search:

- Search for books using their ISBN, title, or author

6.- Data persistence:

- Save books, members, and loans in a JSON file
- Load previously saved information when the application starts
  
7.- Error Handling:

- Validate user input
- Handle duplicate registrations and invalid operations
- Manage missing or corrupted data files
- Handle interruptions using exception handling

Project Files

main.py: contains the main application loop, interactive menu, user input, and program execution.

library.py: contains the library class, which manages books, members, loans, searches, and data persistence.

book.py: Defines the book class and its attributes and methods for managing book information and availability

member.py: Defines the member class and manages member information and active loans

loan.py: Defines the loan class and manages borrowing transactions, return, date, and loan durations

library_data.json: Stores application data in a JSON format, this file is generated automatically when data is saved. There is one JSON file in the repository to make the examples.

The project follows a modular programming approach, separating the responsibilities of each class and file. This makes the application easier to maintain, understand, test, and extend.



