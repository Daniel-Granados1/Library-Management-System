import json

from book import Book
from member import Member
from loan import Loan

class Library:
    """Manages the collection of books, members, and loans in the library."""

    def __init__(self, data_file="library_data.json"):
        self.books = []
        self.members = []
        self.loans = []
        self.data_file = data_file

        self.load_data()

    def find_book(self, isbn):
        """Find a book using its ISBN."""
        for book in self.books:
            if book.isbn == isbn:
                return book

        return None

    def find_member(self, member_id):
        """Find a member using their ID."""
        for member in self.members:
            if member.member_id == member_id:
                return member

        return None 

    def add_book(self, isbn, title, author):
        """Add a new book"""
        if self.find_book(isbn):
            raise ValueError("A book with this ISBN already exists")

        book = Book(isbn, title, author)
        self.books.append(book)

        self.save_data()
        print("Book added successfully.")

    def register_member(self, member_id, name):
        """Register a new library member."""
        if self.find_member(member_id):
            raise ValueError("This member ID is already registered")

        member = Member(member_id, name)
        self.members.append(member)

        self.save_data()
        print("Member registered successfully.")

    def borrow_book(self, isbn, member_id):
        """Register a book borrowing transaction."""
        book = self.find_book(isbn)
        member = self.find_member(member_id)

        if book is None: 
            raise ValueError("Book not found")

        if member is None:
            raise ValueError("Member not found")

        if not book.is_available():
            raise ValueError("This book is already borrowed")

        if len(member.active_loans) >= 3:
            raise ValueError("A member can only borrow up to 3 books at a time")

        book.borrow()

        loan_id = max(
            (loan.loan_id for loan in self.loans),
            default=0
        ) + 1

        loan = Loan(loan_id, isbn, member_id)

        self.loans.append(loan)
        member.add_loan(loan_id)

        self.save_data()

        print(f"Book borrowed successfully. Loan ID: {loan_id}")

    def return_book(self, isbn, member_id):
        """Register the return of a borrowed book"""
        book = self.find_book(isbn)
        member = self.find_member(member_id)

        if book is None or member is None:
            raise ValueError("Book or member not found")

        for loan in self.loans:
            if (
                loan.isbn == isbn 
                and loan.member_id == member_id
                and loan.is_active()
            ):
                loan.close()
                book.return_book()
                member.remove_loan(loan.loan_id)

                self.save_data()

                print("Book returned successfully.")
                print(f"Days borrowed: {loan.days_borrowed()}")

        raise ValueError("No active loan found for this book and member")

    def search_book(self, search_term):
        """Search books by ISBN, title, or author."""
        results = []

        for book in self.books:
            if (
                search_term.lower() in book.title.lower()
                or search_term.lower() in book.author.lower()
                or search_term.lower() in book.isbn.lower()
            ):
                results.append(book)

        return results

    def list_books(self):
        """Display all books in the library."""
        if not self.books:
            print("No books available in the library.")
            return

        for book in self.books:
            status = "Available" if book.available else "Borrowed"

            print(
                f"ISBN: {book.isbn} | "
                f"Title: {book.title} | "
                f"Author: {book.author} | "
                f"Status: {status}"
            )

    def list_members(self):
        """Display all registered members."""
        if not self.members:
            print("No members registered in the library.")
            return

        for member in self.members:
            print(
                f"ID: {member.member_id} | "
                f"Name: {member.name} | "
            )

    def list_active_loans(self):
        """Display all active book borrowing transactions."""
        active_loans = [
            loan for loan in self.loans if loan.is_active()
        ]

        if not active_loans:
            print("No active loans in the library.")
            return

        for loan in active_loans:
            print(
                f"Loan ID: {loan.loan_id} | "
                f"ISBN: {loan.isbn} | "
                f"Member ID: {loan.member_id} | "
                f"Date: {loan.loan_date}"
            )

    def save_data(self):
        """Save all library information into a JSON file."""
        data = {
            "books": [book.to_dict() for book in self.books],
            "members": [member.to_dict() for member in self.members],
            "loans": [loan.to_dict() for loan in self.loans]
        }

        try: 
            with open(self.data_file, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)

        except OSError as error:
            print(f"Error saving data: {error}")


    def load_data(self):
        """Load library information from a JSON file."""
        try:
            with open(self.data_file, "r", encoding="utf-8") as file:
                data = json.load(file)

            self.books = [
                Book(
                    item["isbn"],
                    item["title"],
                    item["author"]
                )
                for item in data.get("books", [])
            ]

            for book, item in zip(self.books, data.get("books", [])):
                book.available = item["available"]

            self.members = [
                Member(
                    item["member_id"],
                    item["name"],
                )
                for item in data.get("members", [])
            ]

            for member, item in zip(
                self.members,
                data.get("members", [])
            ):
                member.active_loans = item.get("active_loans", [])

            self.loans = [
                Loan(
                    item["loan_id"],
                    item["isbn"],
                    item["member_id"],
                    item["loan_date"],
                    item["return_date"]
                )
                for item in data.get("loans", [])
            ]

            print("Library data loaded successfully.")

        except FileNotFoundError:
            print("No previous data found. Starting a new library.")

        except json.JSONDecodeError:
            print("The data file is corrupted or contains invalid JSON file.")