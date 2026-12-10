from library import Library

def display_menu():
    """Display the main menu options."""
    print("\nLibrary Management System")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Search Books")
    print("6. List of Books")
    print("7. List Members")
    print("8. List loans")
    print("9. Exit")
    
def main():
    """Run the Library Management System."""
    library = Library()

    while True:
        display_menu()

        try: 
            option = int(input("Select an option (1-9): "))

            if option == 1:
                isbn = input("Enter ISBN: ").strip()
                title = input("Enter Title: ").strip()
                author = input("Enter Author: ").strip()

                if not isbn or not title or not author:
                    print("All fields are required. Please try again.")
                    continue

                library.add_book(isbn, title, author)

            elif option == 2:
                member_id = int(input("Enter Member ID: "))
                name = input("Enter Member Name: ").strip()

                if not name:
                    print("Member name is required. Please try again.")
                    continue

                library.register_member(member_id, name)
            
            elif option == 3:
                isbn = input("Enter book ISBN: ").strip()
                member_id = int(input("Enter Member ID: "))

                library.borrow_book(isbn, member_id)

            elif option == 4:
                isbn = input("Enter book ISBN: ").strip()
                member_id = int(input("Enter Member ID: "))

                library.return_book(isbn, member_id)

            elif option == 5:
                search_term = input(
                    "Enter ISBN, title, or author: "
                ).strip()

                results = library.search_book(search_term)

                if results:
                    for book in results:
                        print(
                            f"{book.isbn} - {book.author}"
                            f"({"Available" if book.available else "Borrowed"})"
                        )

                else:
                    print("No books found.")

            elif option == 6:
                library.list_books()

            elif option == 7:
                library.list_members()

            elif option == 8:
                library.list_active_loans()

            elif option == 9:
                library.save_data()
                print("Thank you for using the Library Management System. Goodbye!")
                break

            else:
                print("Invalid option. Please select a number between 1 and 9.")

        except ValueError as error:
            print(f"Input error: {error}")

        except KeyboardInterrupt:
            print("\nExiting the Library Management System. Goodbye!")
            break

if __name__ == "__main__":
    main()