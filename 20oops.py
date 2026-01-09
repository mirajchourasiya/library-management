# class student:
#     def __init__(self,name,marks,subject):
#         self.name=name
#         self.marks=marks
#         self.subject=subject
#         self.grade=None
    
#         pass

student_count=0
class account:
    
    student_count=0

    def __init__(self,name,balance,password):
        self.name=name
        self.balance=balance
        self.__password=password
        account.student_count+=1

    def deposit(self,amount):
     if amount>0:
        self.balance +=amount #balance mai self laagana ho kyuki yeh instance pe ha
        print(f"deposited:{amount},new balance;{self.balance}")
     else:
        print("invalid amount")    


    def withdraw(self,amount):
       if amount>self.balance:
          print("insufficient balance")
       elif amount>0 and amount<=self.balance:
          self.balance-=amount
          print(f"withdrwan:{amount}. new balance:{self.balance}")
       else:
          print("invalid amount")

    def get_balance(self):
       print(f"total balance for {self.name}:",self.balance)

    def check_password(self,password):
       if password==self.__password:
           print("access grant")   
           return True
       else:
          print("bhag ja")
          return False  
       
    @classmethod
    def get_count(cls):
        return cls.student_count
       
account.student_count
account.get_count()


user1=account("sid",100,"1234")
user2=account("karthik",200,"5678")

user1.get_balance()

users=[user1,user2]

def get_menu(user):
   print(f"welcome{user.name}!")
   print("1.get balance")
   print("2.withdraw")
   print("3.deposit")
   print("4.exit")

def login():
   username=input("enter your name")
   password=input("enter password")
   for user in users:               
      if username==user.name:
         if user.check_password(password):
            return user
      
while True:
   user=login()
   if user:
      while True:
     
       get_menu(user)
       choice=int(input("enter choice"))
       if choice==1:
          user.get_balance()
       elif choice==2:
         amount=float(input("enter amount to withdraw"))
         user.withdraw(amount)
       elif choice==3:
         amount=float(input("enter amount to deposit"))
         user.deposit(amount)
       else:
        print("logging out!")
        break     