# Q1:
print("Q1: Print numbers from 1 to 100")
i = 1 
while i <= 100 : 
    print(i)
    i += 1 

print()


# Q2: 
print("Q2: Print numbers from 100 to 1")
i = 100 
while i >= 1 : 
    print(i)
    i -= 1

print()


# Q3: 
print("Q3: Print the multiplication table of a number n")
n = int(input("Enter the number: "))
print("Multiple of number:", n)

i = 1
while i <= 10 :
    print(n, "*", i, "=", n * i)
    i += 1 

print()
# Remember: Always start the multiplication from 1 not 0 


# Q4: 
print("Q4: Print the elements of the following list using a loop")

list = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
print(type(list))

i = 0
while i < len(list) : 
    print(list[i])
    i += 1

print()


# Q5: 
print("Q5: Search for a number x in this tuple using loop")
print("[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]")

tup = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
x = int(input("Search for a number: "))

bool = False
i = 0
while i < len(tup) : 
    if x == tup[i] : 
        bool = True
        break
    i += 1

if bool == 1 : 
    print("Number found at index", tup.index(x))
else : 
    print("Number not found")
    
# Observation 
# tup.index(x)        # Error when x not found, even written in the if condition
# ValueError: list.index(x): x not in list
