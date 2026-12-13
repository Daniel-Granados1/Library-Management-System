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

<img width="258" height="285" alt="imagen" src="https://github.com/user-attachments/assets/d0916eb7-e5fd-410b-95c8-60d185f1d32a" /> <img width="250" height="287" alt="imagen" src="https://github.com/user-attachments/assets/bf6509fd-e469-4dec-865d-77bc0e1c58b4" /> <img width="389" height="284" alt="imagen" src="https://github.com/user-attachments/assets/4b1d3849-5a1a-401f-8c3a-0f085c793957" />


Example 2: Registering a Member

Example 3: Borrowing a Book

Example 4: Returning a Book

Example 5: Searching Books

Example 6: Listing Books

Example 7: Listing Members

Example 8: Exiting the Application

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

library_data.json: Stores application data in a JSON format, this file is generated automatically when data is saved.

The project follows a modular programming approach, separating the responsibilities of each class and file. This makes the application easier to maintain, understand, test, and extend.



