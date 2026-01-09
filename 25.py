class Book:
    def book_info(self , title , author , copies):
        self.title = title 
        self.author = author 
        self.copies = copies 
        
        return title , author , copies 
    
    def borrow_book(self , copies ):
        if self.copies <= 0:
            raise ValueError("no copy available for borrowing")

        self.copies -= 1 
        print ("book issued successfully")
        print ("copies available after issuing" , copies)
        
        return self 
    
    def return_book(self , copies):
        self.copies += 1 
        print("book returned successfully")
        print ("copies available after returning" , copies )

class Member:
    def __init__(self,name):
        self.name = name 
        self.borrowed_books = []
        
    def borrow(self , book : Book): #(why book:Book that book paramenter will have all parameter from Book class )
        if len (self.borrowed_books) >= 3:
            raise ValueError("cannot borrow more than 3 books at a time")     #difference between valueerror and print error are used to keep record of what went wrong during execution
        book.borrow_book()                                                     # raise means giving more priority of error 
        
        self.borrowed_books.append(book.title)
    
    def return_book (self , book : Book):
        if book.title not in self.borrowed_books:
            raise ValueError("this book was not borrowed by member")
        book.return_book()
        
        self.borrowed_books.remove(book.title)        


class Library:
    books = []
    members = []
    
    @classmethod
    def add_book(cls , book : Book):
        cls.books.append(book)
        
    @classmethod
    def register_member(cls, member : Member):
        cls.members.append(member)
        
    def view_books(self):
        if not self.books:
            print("books not available to display")
            
        print (f" AVAILABLE BOOKS" ^ 40)
        for book in self.books:
            print (f"Title: {book.title} ,Author: {book.author} , copies available {book.copies}")
            
        
    def generate_borrowed_books_report(self):
        print(f"Library Report" ^ 40)
        for idx , member in enumerate(Library.members):
            for book in member.borrowed_books:
                print(f"{member.name}")
                print(f"{books}")


def menu():
    print("1 . Add Book ")
    print("2 . Register Member")
    print("3 . Borrow Book")
    print("4 . Return Book")
    print("5 . View all Books")
    print("6 . Generate Borrow Book Report")
    print("7 . Exit")
    
    
while True:
    choice = int(input("enter choice number"))
     
    if choice == 1:
        title = input("Enter title")
        author= input("Enter author")
        copies = int(input("Enter no. of copies"))
        
        book = Book(title , author , copies)
        Library.add_book(book)
        print ("book added successfully ")
        
    elif choice == 2:
        name = input("Enter member name")
        member = Member(name)
        Library.register_member()
        print ("Member registered successfully")
        
    elif choice == 3:
         member_name=input("enter your book name ")
         book_title=input("enter the book title:")

         member=next((m for m in Library.members if m.name==member_name),None)
         book=next((b for b in Library.books if b.title==book_title),None)

         if member is None
            