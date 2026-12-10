class Book: #Name of the class is Book
    """ Represents a book in the library."""
    def __init__(self, isbn, title, author): # (_init_): Constructor, (self): make reference to the actual object, 
        self.isbn = isbn # (ISBN): International Standard Book Number
        self.title = title # (.title): Atributte of the object
        self.author = author
        self.available = True # bool value True because when we register a new book it will be Available

    def is_available(self):
        """Check if the book is available for borrowing."""
        return self.available # consult the especific object with "self" "."" to a access to the value of "Available"

    def borrow(self):
        """Mark the book as borrowed."""
        if self.available:
            self.available = False # If the book is Available, it changes the value to FALSE insted the TRUE
            return True
        
        return False # IF the condition is not, python continues

    def return_book(self):
        """Mark the book as available after being returned."""
        if not self.available: # (not): In this case is to invert the boolean values, if the book is NOT available, we can return it
            self.available = True # Once returned, it becomes available again
            return True

        return False

    def to_dict(self):
        """Convert the book object to a dictionary representation."""
        return {
            "isbn": self.isbn,
            "title": self.title,
            "author": self.author,
            "available": self.available
        }