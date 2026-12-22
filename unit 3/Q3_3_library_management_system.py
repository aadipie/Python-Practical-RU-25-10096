# Name: Aditya Kumar
# ERP: RU-25-10096
# Unit: 3
# Question Number: 3.3

from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        if not self.validate_isbn(isbn):
            raise ValueError("ISBN must contain 10 or 13 digits.")
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed = {}
        self.fine_balance = 0.0

class Library:
    DEFAULT_LOAN_DAYS = 14
    FINE_PER_DAY = 5.0

    def __init__(self):
        self.catalog, self.members, self.log = {}, {}, []

    @classmethod
    def set_loan_days(cls, days):
        if days <= 0: raise ValueError("Loan days must be positive.")
        cls.DEFAULT_LOAN_DAYS = days

    def add_book(self, book):
        if book.isbn in self.catalog: raise ValueError("ISBN already exists.")
        self.catalog[book.isbn] = book

    def add_member(self, member):
        if member.member_id in self.members: raise ValueError("Member ID already exists.")
        self.members[member.member_id] = member

    def search(self, query):
        return [b for b in self.catalog.values()
                if query.lower() in b.title.lower() or query.lower() in b.author.lower()]

    def issue(self, isbn, member_id):
        book, member = self.catalog[isbn], self.members[member_id]
        if not book.available: raise ValueError("Book is unavailable.")
        if len(member.borrowed) >= 3: raise ValueError("Borrowing limit (3 books) reached.")
        book.available = False
        due = date.today() + timedelta(days=self.DEFAULT_LOAN_DAYS)
        member.borrowed[isbn] = due
        self.log.append(f"ISSUED {isbn} to {member_id}; due {due}")
        return due

    def return_book(self, isbn, member_id, return_date=None):
        member, book = self.members[member_id], self.catalog[isbn]
        if isbn not in member.borrowed: raise ValueError("This member has not borrowed that book.")
        returned = return_date or date.today()
        due = member.borrowed.pop(isbn)
        late_days = max(0, (returned - due).days)
        fine = late_days * self.FINE_PER_DAY
        member.fine_balance += fine
        book.available = True
        self.log.append(f"RETURNED {isbn} by {member_id}; fine Rs.{fine:.2f}")
        return fine

library = Library()
for book in [
    Book("9780131103627", "The C Programming Language", "Kernighan and Ritchie"),
    Book("9780132350884", "Clean Code", "Robert C. Martin"),
    Book("9781491957660", "Learning Python", "Mark Lutz"),
]:
    library.add_book(book)
for member in [Member("M01", "Anirudh"), Member("M02", "Riya")]:
    library.add_member(member)

while True:
    print("\n1.List books 2.Search 3.Issue 4.Return 5.Add member 6.Set loan days 7.View log 0.Exit")
    choice = input("Choose: ").strip()
    try:
        if choice == "0": break
        elif choice == "1":
            for b in library.catalog.values():
                print(b.isbn, "-", b.title, "by", b.author, "|", "Available" if b.available else "Issued")
        elif choice == "2":
            for b in library.search(input("Title/author: ")):
                print(b.title, "-", b.author, "|", "Available" if b.available else "Issued")
        elif choice == "3":
            due = library.issue(input("ISBN: ").strip(), input("Member ID: ").strip())
            print("Book issued. Due date:", due)
        elif choice == "4":
            fine = library.return_book(input("ISBN: ").strip(), input("Member ID: ").strip())
            print(f"Book returned. Fine: Rs.{fine:.2f}")
        elif choice == "5":
            library.add_member(Member(input("New member ID: "), input("Name: ")))
            print("Member added.")
        elif choice == "6":
            Library.set_loan_days(int(input("New loan period in days: ")))
            print("Loan period updated.")
        elif choice == "7":
            print("\n".join(library.log) or "No transactions yet.")
        else:
            print("Invalid choice.")
    except (KeyError, ValueError) as error:
        print("Operation failed:", error)
