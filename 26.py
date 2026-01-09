class Book:
    def __init__(self, title, author, copies):
        self.title = title
        self.author = author
        self.copies = copies

    def borrow_book(self):
        if self.copies <= 0:
            raise ValueError("No copies available for borrowing")
        self.copies -= 1

    def return_book(self):
        self.copies += 1


class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []

    def borrow(self, book):
        if len(self.borrowed_books) >= 3:
            raise ValueError("Cannot borrow more than 3 books.")
        book.borrow_book()
        self.borrowed_books.append(book.title)

    def return_book(self, book):
        if book.title not in self.borrowed_books:
            raise ValueError("This book was not borrowed by the member.")
        book.return_book()
        self.borrowed_books.remove(book.title)


class Library:
    books = []
    members = []

    @classmethod
    def add_book(cls, book):
        cls.books.append(book)

    @classmethod
    def register_member(cls, member):
        cls.members.append(member)

    def view_books(self):
        print("\nAvailable Books:")
        for book in self.books:
            print(f"Title: {book.title}, Author: {book.author}, Copies: {book.copies}")

    def generate_borrowed_books_report(self):
        print("\nBorrowed Books Report:")
        for member in self.members:
            if member.borrowed_books:
                print(f"{member.name} borrowed: {', '.join(member.borrowed_books)}")
            else:
                print(f"{member.name} has not borrowed any books.")


# -------- MENU DRIVEN PROGRAM --------

library = Library()

while True:
    print("\n--- Library Management System ---")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. View All Books")
    print("6. Borrowed Books Report")
    print("7. Exit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            title = input("Enter book title: ")
            author = input("Enter author name: ")
            copies = int(input("Enter number of copies: "))
            library.add_book(Book(title, author, copies))
            print("Book added successfully.")

        elif choice == "2":
            name = input("Enter member name: ")
            library.register_member(Member(name))
            print("Member registered successfully.")

        elif choice == "3":
            member_name = input("Enter member name: ")
            book_title = input("Enter book title: ")

            member = next(m for m in library.members if m.name == member_name)
            book = next(b for b in library.books if b.title == book_title)

            member.borrow(book)
            print("Book borrowed successfully.")

        elif choice == "4":
            member_name = input("Enter member name: ")
            book_title = input("Enter book title: ")

            member = next(m for m in library.members if m.name == member_name)
            book = next(b for b in library.books if b.title == book_title)

            member.return_book(book)
            print("Book returned successfully.")

        elif choice == "5":
            library.view_books()

        elif choice == "6":
            library.generate_borrowed_books_report()

        elif choice == "7":
            print("Exiting system...")
            break

        else:
            print("Invalid choice. Try again.")

    except Exception as e:
        print("Error:", e)
