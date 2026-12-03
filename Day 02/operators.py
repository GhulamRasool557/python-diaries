# arithmetic operators 
n1 = 5
n2 = 2

print("There are two numbers:", n1, "and", n2)
# print(f"Two number are {n1} and {n2}")      # this is also good method 

print("Using Arithmetic Operators")
print("Sum:", n1 + n2)
print("Subtraction:", n1 - n2)
print("Multiplication:", n1 * n2)
print("Division:", n1 / n2)      # division always give result in float 
print("Module:", n1 % n2)      # gives remainder 
print("Power:", n1 ** n2)     # 5 power 2 = 25 
print()

# rational operators
n3 = 50 
n4 = 20 

print("Two number are", n3, "and", n4)

print("Using Rational Operators")
print("==", n3 == n4)       # False 
print("!=", n3 != n4)       # True 
print(">", n3 > n4)         # True 
print(">=", n3 >= n4)       # True 
print("<", n3 < n4)         # False 
print("<=", n3 <= n4)       # False 
print()

#assignment operators 

print("using assignment operators")
n5 = 10 
n5 += 10 
print("Sum:", n5)       # 20 

n6 = 20 
n6 -= 5 
print("Subtract:", n6)      # 15 

n7 = 5
n7 *= 2 
print("Multiplication:", n7)        # 10 

n8 = 10 
n8 /= 2
print("Division: ", n8)         # 5.0 

n9 = 13
n9 %= 2 
print("Module:", n9)            # 1 

n10 = 10 
n10 **= 2 
print("Power:", n10)            # 100
print()

# logical operators (not, and, or)
n11 = 50 
n12 = 30 

print("logical operators")
print(not False)
print(not True)
print(not (n11 > n12))

n13 = True 
n14 = False 
print("and Operator:", n13 and n14)
print("or Operator:", n13 or n14)

print("or Operator:", (n11 == n12) or (n11 > n12))
