#princeshorario
import datetime

class Book:
    def __init__(self, book_id, title, author, available=True):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = available

class Member:
    def __init__(self, member_id, name, email):
        self.member_id = member_id
        self.name = name
        self.email = email

class Loan:
    def __init__(self, loan_id, book_id, member_id, loan_date, return_date=None, is_active=True):
        self.loan_id = loan_id
        self.book_id = book_id
        self.member_id = member_id
        self.loan_date = loan_date
        self.return_date = return_date
        self.is_active = is_active

class LibraryService:
    def __init__(self):
        self._books = {}
        self._members = {}
        self._loans = {}
        self._loan_id_counter = 0

    def add_book(self, book_id, title, author):
        if book_id in self._books:
            print("Book ID already exists.")
            return
        book = Book(book_id, title, author, True)
        self._books[book_id] = book
        print(f"Book added: {title}")

    def register_member(self, member_id, name, email):
        if member_id in self._members:
            print("Member ID already exists.")
            return
        member = Member(member_id, name, email)
        self._members[member_id] = member
        print(f"Member registered: {name}")

    def borrow_book(self, book_id, member_id):
        book = self._books.get(book_id)
        if book is None:
            print("Book not found.")
            return
        member = self._members.get(member_id)
        if member is None:
            print("Member not found.")
            return
        if not book.available:
            print("Book is not available.")
            return
        self._loan_id_counter += 1
        loan_id = f"L{self._loan_id_counter:04d}"
        loan_date = datetime.date.today().strftime("%Y-%m-%d")
        loan = Loan(loan_id, book_id, member_id, loan_date)
        self._loans[loan_id] = loan
        book.available = False
        print(f"Book borrowed: {book.title}")

    def return_book(self, book_id):
        book = self._books.get(book_id)
        if book is None:
            print("Book not found.")
            return
        active_loan = None
        for loan in self._loans.values():
            if loan.book_id == book_id and loan.is_active:
                active_loan = loan
                break
        if active_loan is None:
            print("No active loan for this book.")
            return
        active_loan.is_active = False
        active_loan.return_date = datetime.date.today().strftime("%Y-%m-%d")
        book.available = True
        print(f"Book returned: {book.title}")

    def view_books(self):
        return list(self._books.values())

    def view_members(self):
        return list(self._members.values())

    def view_loans(self):
        return list(self._loans.values())

def display_menu():
    print("\nLibrary Management System")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. View Books")
    print("6. View Members")
    print("7. View Loans")
    print("8. Exit")

def main():
    service = LibraryService()
    while True:
        display_menu()
        choice = input("Enter your choice: ")
        if choice == '1':
            book_id = input("Book ID: ")
            title = input("Book Title: ")
            author = input("Book Author: ")
            service.add_book(book_id, title, author)
        elif choice == '2':
            member_id = input("Member ID: ")
            name = input("Member Name: ")
            email = input("Member Email: ")
            service.register_member(member_id, name, email)
        elif choice == '3':
            book_id = input("Book ID: ")
            member_id = input("Member ID: ")
            service.borrow_book(book_id, member_id)
        elif choice == '4':
            book_id = input("Book ID: ")
            service.return_book(book_id)
        elif choice == '5':
            books = service.view_books()
            if not books:
                print("No books found.")
            else:
                print("Books:")
                for book in books:
                    status = "Available" if book.available else "Borrowed"
                    print(f"{book.book_id} - {book.title} by {book.author} [{status}]")
        elif choice == '6':
            members = service.view_members()
            if not members:
                print("No members found.")
            else:
                print("Members:")
                for member in members:
                    print(f"{member.member_id} - {member.name} ({member.email})")
        elif choice == '7':
            loans = service.view_loans()
            if not loans:
                print("No loans found.")
            else:
                print("Loans:")
                for loan in loans:
                    status = "Active" if loan.is_active else "Returned"
                    print(f"{loan.loan_id} - Book: {loan.book_id}, Member: {loan.member_id}, Date: {loan.loan_date}, Status: {status}")
        elif choice == '8':
            print("Program closed.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
