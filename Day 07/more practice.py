# Reminder: Comes here in last, Once you have understood all other things with this day

# Let's Practice 

# Qs: 
print("WAP to find the sum of first n numbers.")

# Attempt 01: using while loop 
print("using while loop")
user = int(input("Enter the number: "))

i = 0
sum = 0
while i <= user : 
    sum += i
    i += 1
print("Sum of first", user, "numbers:", sum)
print()


# Attempt 02: using for loop (Better)
print("using for loop")
user = int(input("Enter the number: "))

sum = 0
for el in range(user + 1) : 
    sum += el 
print("Sum of first", user, "numbers:", sum)
print()



# Qs: 
print("WAP to find the factorial of first n numbers.")

# Attempt 01: using while loop 
print("using for loop")
user = int(input("Enter the number: "))
 
fact = 1 
for el in range(1 ,user + 1) : 
    fact *= el
print("Factorial of first", user, "numbers:", fact)
print()


# Attempt 02: using while loop 
print("using while loop")
user = int(input("Enter the number: "))

i = 1
fact = 1
while i <= user : 
    fact *= i 
    i += 1 
print("Factorial of first", user, "numbers:", fact)
