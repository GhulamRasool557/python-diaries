# Let's Practice 

# Q1: Write a Program to input 2 numbers & print their sum 
print("Finding the sum of two number")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

print("Sum =", num1 + num2)
print()

# Q2: WAP(write a program) to input side of a Square & print its area. 
print("Finding the area of Square")
num3 = float(input("Enter a single side: "))

print("area =", num3 * num3)
# print ("area =", num3 ** 2)
print()

# Q3: WAP to input two sides of a Rectangle & print its area.
print("Finding the area of Rectangle") 
length = float(input("Enter first number: "))
width = float(input("Enter second number: "))

print("area =", length * width)
print()

# Q4: WAP to input a radius of circle and print the area 
print("Finding the area of Circle")
radius = float(input("Enter the radius: "))

print("area =", 3.14 * (radius ** 2))
print()

# Q5: WAP to input base and height of Triangle and print the area 
print("Finding the area of Triangle")
base = float(input("Enter the base: "))
height = float(input("Enter the height: "))

print("area =", 0.5 * (base * height))
print()

# Q6: WAP to input 2 floating numbers & print their average 
print("Finding the average of two floating numbers")
num4 = float(input("Enter the first number: "))
num5 = float(input("Enter the second number: "))

print("average =", (num4 + num5) / 2)
print()


# Q7: WAP to input 2 numbers, a and b
# print True if a is greater than or equal to b. 
# if not print False 
print("checking a is (greater than or equal) or less to b")

a = float(input("Enter number a: "))
b = float(input("Enter number b: "))

if (a >= b):
    print("True")
else:
    print("False")

# print(a >= b)     # This will result in True or False 
print()
