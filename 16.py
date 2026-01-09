#functions
# text="heloo"
# print(text.strip())

# def greet():
#     print("hello welcome")

# greet()   

# def greet(name):
#     print("hello",name)
# greet("mihir")    

# def add(a,b):
#     print(a+b)
# add(25,6)    

# def square(n):
#     return n*n
# result=square(5)
# print(result)

# def is_even(n):
#     if n%2==0:
#         return"yess its even "
#     else:
#         return"no its odd"
# output=is_even(10)    
# print(output)

# def greet(name="guest"):
#     print("hello",name)

# greet()            
        
# def student(name,age):
#     print(name,age)
# student(name="nikhil",age=20)    
# student("dfs",20)

#local and global variable

# def greet():
#     print("hello world")
# greet()    

# def user(name):
#     print("hey",name,"go nowwwwwww")
# user("miraj")    

# def l_num(a,b):
#     if a>b:
#         print(a)
#     else:
#         print(b) 
# l_num(36,50)           

#sum of 1st n natural no
# def sum_natural(n):
#     a=n*(n+1)//2
#     return a
# result=sum_natural(5)
# print(result)

#func to return factorial of n no
# def factorial(n):
#     fact = 1
#     for i in range(1, n + 1):
#         fact *= i
#     return fact

# # example
# n = 5
# print("Factorial of", n, "is:", factorial(n))

def rev_no(a):
    b=[a]
    b.reverse()
    return b
result=rev_no()
print(result)

