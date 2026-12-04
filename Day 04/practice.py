# Practice Questions 

print("Qs: WAP to input user's first name & print its length")
first_name = input("Enter your first name: ")
print(len(first_name))

print("Qs: WAP to find the occurrence of '$' in a string")
str = "1$ plus 2$ is equal to 3$"
print(str.count("$"))

print("Qs: WAP to check if a number entered by the user is odd or even") 
num = int(input("Enter the number: "))
if (num % 2 == 0): 
    print("Number", num, "is even")
else: 
    print("Number", num, "is odd")

print("Qs: WAP to find the greatest of 3 numbers entered by the user")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if (a > b and a > c):
    print("Number", a, "is the largest")
elif (b > c): 
    print("Number", b, "is the largest")
else:
    print("Number", c, "is the largest")

print("Qs: WAP to check if a number is a multiple of 7 or not")
x = int(input("Enter a number: "))

if (x % 7 == 0):
    print("Number", x, "is multiple of 7")
else:
    print("Number", x, "is not multiple of 7")
