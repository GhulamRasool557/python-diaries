print("Task 01")

light = input("light : ")

if (light == "red"):
    print("stop")    
elif (light == "yellow"):
    print("look")
elif (light == "green"):
    print("go")
else: 
    print("Light is broken")    


print("Task 02")

marks = int(input("marks = "))

if (marks >= 90):
    print("A")
elif (marks >= 80 and marks < 90):
    print("B")
elif (marks >= 70 and marks < 80):
    print("C")
elif (marks >= 60 and marks < 70): 
    print("D")
else: 
    print("F")   


print("Task 03")

A = int(input("A : "))
G = input("M/F : ")

if ((A  == 3 or A == 2) and G == "M"):
    print("fee is 100")
elif (A == 3 or A == 4 or G == "F"):
    print("fee is 200")
elif (A == 5 and G == "M"):
    print("fee is 300")
else: 
    print("no fee")
    