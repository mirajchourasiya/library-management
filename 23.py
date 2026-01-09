class book:


    def __init__(self,title,author,copies):
        self.title=title
        self.author=author
        self.copies=copies

    def borrow_book(self,b_copies):
        if b_copies<=0:
           print("no copies avaialable")

        elif b_copies>self.copies:
            
            print("Not enough copies available")
        else:
            self.copies-=b_copies
            print(f"Copies left: {self.copies}")    

    def return_book(self,r_book):
        if r_book>0:
            self.copies+=r_book
            print(f"updated copies:{self.copies}")
book1=book("a","b",10)
book2=book("d","e",20) 
book1.return_book(4) 