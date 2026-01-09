def user_input():
    student=input("enter student name: ")

            
    marks=[]
    for i in range(1,6):
        while True:
            mark=int(float(input(f"enter marks for subject{i}: ")))
            if 0<=mark<=100:
                marks.append(mark)
                break
            else:
                print("invalid markd,please enter between 0 and 100, ")
                

    return student, marks    


def calculate_avg(marks: list[float]):
    avg=sum(marks)/len(marks)
    return avg


def assign_grade(avg):
    if avg>=90 :
        return "A"
    if avg>=80 :
        return "B"
    if avg>=70 :
        return "C"
    if avg>=60 :
        return "D"
    if avg>=50 :
        return "E"
    else:
        return"fail"
    
def pass_or_fail(avg):
    if avg>=50:
        return "pass"
    else:
        return"fail"

def display_result(student,avg,grade,status):
    print("---result---")
    print(f"student name:{student}")
    print(f"average:{avg}")
    print(f"grade:{grade}")
    print(f"status:{status}")

while True:
    student,marks=user_input()
    avg= calculate_avg(marks)
    grade=assign_grade(avg)
    status=pass_or_fail(avg)  
    display_result(student,avg,grade,status)  
    next=input("do you want to continue?yes/no: ")
    if next=="yes":
        continue
    else:
        break
