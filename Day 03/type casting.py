# type casting 
print("type casting")
num1 = 1.5 
num2 = "2"

print(type(num2))       # string 
# print("Sum of two numbers:", num1 + num2)     # Error

num2 = float(num2)      # Type casting 

print(type(num2))       # float 
print("Sum of two numbers:", num1 + num2)
