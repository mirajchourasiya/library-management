# students=["alice","bob","charlie","david"]
# attendance=[True,False,True,True]

# for idx,students in enumerate(students):
#     print(f"roll{idx}: {students}-{"present " if attendance[idx] else "absent"}")

# for idx,(students,status) in enumerate(zip(students,attendance)) :
#     print(f"roll {idx}: {students}- {"present " if attendance[idx] else "absent"}") 

# for i in range(1,4):
#     for j in range(1,11):
#         print(f"{i}x{j}={i*j}")
#     print("-----")    

# for i in range(1,11,1):
#     for j in range(11,0,-5):
#         print(j*"*",i*"*")

# for i in range(5):
#     print(f"{(5-i)*" "} {((2*i)-1)*"*"}")

# for i in range(1,10,2):  #ma ka bhos
#     print((i*"*").center(10))
# for i in range(10-3,0,-2):
#         print((i*"*").center(10-1))




star=int(input("enter your value "))
#star=5
scar=star-3
for i in range(star):
    if i==0 or i==star-1:
        print("* "*star)
    else:
        print("*"+" "*(star+scar)+"*")  
    
# 0=3


