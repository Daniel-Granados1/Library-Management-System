class Member: 
    """Represents a registered member of the library."""

    def __init__(self, member_id, name): # (_init_): Constructor, (self): make reference to the actual object
        self.member_id = member_id # Atributes of the object 
        self.name = name
        self.active_loans = [] # Create a empty list. We need to store the identifiers of the loans that each member has active.

    def add_loan(self, loan_id): # (self): actual member, (loan_id): identifier of the loan we want to add.
        """Add a loan to the member's active loans."""
        if loan_id not in self.active_loans: # (NOT IN): This operator checks whether an element is NOT in a list
            self.active_loans.append(loan_id) # (append()): adds an element to the end of a list.

    def remove_loan(self, loan_id):
        """Remove a loan from the members active loans."""
        if loan_id in self.active_loans: # (in): This operator checks whether an element exists within a list
            self.active_loans.remove(loan_id) # (remove): removes a specific element from a list

    def has_active_loan(self, isbn, loans):
        """Check if the member has borrowed a specific book."""
        for loan in loans: # (for): Its function is to iterate through all the elements of a collection
            if( #three conditions that must be met
                loan.member_id == self.member_id #the loan belongs to the current member
                and loan.isbn == isbn #corresponds to the book we are looking for.
                and loan.is_active() #the loan is still active
            ):
                return True #If all three conditions are true, the "if" is executed
            
        return False # There is no active loan for that book

    def to_dict(self):
        """Convert member information into a dictionary representation."""
        return {
            "member_id": self.member_id,
            "name": self.name,
            "active_loans": self.active_loans
        }
    