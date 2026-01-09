class book:


    def __init__(self,title,author,copies):
        self.title=title
        self.author=author
        self.copies=copies

    def borrow_book(self,b_copies):
        if b_copies==0:
           print("no copies avaialable")

        elif b_copies>0 and b_copies<=self.copies:
            self.copies-=b_copies
            print(f"no of copies available: {b_copies}")
        else:
            print("invalid input")    

    def return_book(self,r_book):
        if r_book>0:
            self.copies+=r_book
            print(f"old copies:{self.copies},new available copies:{r_book}")

book1=["a","b",10]
book2=["d","e",20]  
book1.return_book(5)      



