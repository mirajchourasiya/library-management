import random

def basic_employeedetail():
    name=str(input("name= "))
    basicsalary =int(input("salary= " ))
    experience=float(input("experience= "))
    return name,basicsalary,experience

def calculate(basicsalary):
    hra=((0.2)*int(basicsalary))
    da=(0.15)*int(basicsalary)  
    rdom= random.randint(5,25)
    exp_bonus=(rdom/100)*basicsalary

    pf_deduction=(0.12*(basicsalary))
    return hra,da,exp_bonus,pf_deduction

def gross_salary(basicsalary,hra,da,exp_bonus):
    g_salary=basicsalary+hra+da+exp_bonus
    return g_salary

def tax_deduction(g_salary):
    if g_salary<=50000:
        tax_d=g_salary
    elif 50001<g_salary<=100000:
        tax_d=(0.1*g_salary) 
    else:
        tax_d=(0.2*g_salary)  
    return tax_d 

def net_salary(g_salary,tax_d,pf_deduction):
    netsalary=g_salary-tax_d-pf_deduction
    return netsalary

def call_f(name,basicsalary,experience,hra,da,exp_bonus,pf_deduction,g_salary,tax_d,netsalary):
    print("your name=",name,"your base income=",basicsalary,"years of experience=",experience)     
    print("hra=",hra)
    print("da=",da)
    print("experience bonus=",exp_bonus)
    print("pf=",pf_deduction)
    print("gross salary=",g_salary)
    print("tax deduction=",tax_d)
    print("your net salary=",netsalary)

name,basicsalary,experience=basic_employeedetail()
hra,da,exp_bonus,pf_deduction=calculate(basicsalary)
g_salary=gross_salary(basicsalary,hra,da,exp_bonus)
tax_d=tax_deduction(g_salary)
netsalary=net_salary(g_salary,tax_d,pf_deduction)
call_f(name,basicsalary,experience,hra,da,exp_bonus,pf_deduction,g_salary,tax_d,netsalary)