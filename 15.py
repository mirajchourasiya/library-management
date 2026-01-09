dict={"indore":1,"bhopal":2,"mhow":3,"guna":4,"sehore":5}

for key in dict:
    print(key)

dict["dhar"]=6
print(dict)

del dict["bhopal"]
print(dict)

for value in dict.values():
    print(value)

    