from datetime import date 

class Loan: 
    """Represents a book borrowing transaction in the library."""

    def __init__(
            self,
            loan_id,
            isbn, 
            member_id,
            loan_date=None,
            return_date=None

    ):

        self.loan_id = loan_id
        self.isbn = isbn
        self.member_id = member_id

        self.loan_date = loan_date or date.today().isoformat()
        self.return_date = return_date

    def is_active(self):
        """Check if the loan is still active."""
        return self.return_date is None

    def close(self):
        """Register the return of the date of the loan."""
        if self.is_active():
            self.return_date = date.today().isoformat()
            return True

        return False

    def days_borrowed(self):
        """Calculate the number of days the book has been borrowed."""
        start_date = date.fromisoformat(self.loan_date)

        if self.return_date:
            end_date = date.fromisoformat(self.return_date)
        else:
            end_date = date.today()

        return (end_date - start_date).days

    def to_dict(self):
        """Convert loan information into a dictionary representation."""
        return {
            "loan_id": self.loan_id,
            "isbn": self.isbn,
            "member_id": self.member_id,
            "loan_date": self.loan_date,
            "return_date": self.return_date
        }

    