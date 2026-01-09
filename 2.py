#take single input from user for temp if input is in f convert it in c or vice versa

a=(input("type your value in c or f= "))
if a.endswith("c"):
    x=int(a[:-1])
    print("your temp in f is =",((x*9/5)+32))

else:
    x=int(a[:-1])
    print("your temp in c is =",((x-32)*5/9))    
