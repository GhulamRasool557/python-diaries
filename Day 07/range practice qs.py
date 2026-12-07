# Range practice questions  

# 01 
# print(range(10))     # output: range(0, 10)

# 02
# seq = range(10)
# print(seq)           # output: range(0, 10)


# Qs: 
print("Qs 01: WAP to print numbers from 1 to 100")

for el in range(1, 101) : 
    print(el)
print()


# Qs: 
print("Qs 02: WAP to print numbers from 100 to 1")

for el in range(100, 0, -1) : 
    print(el)
print()


# Qs:
print("Qs 03: WAP to print even numbers till 100")

seq = range(0, 101, 2)

for el in seq : 
    print(el)
print()


# Qs:
print("Qs 04: WAP to print odd numbers till 100") 

seq = range(1, 100, 2) 

for el in seq : 
    print(el)
print()


# Qs: 
print("Qs 05: WAP to print the multiplication table of a number n")

user = int(input("Enter the number: "))

for el in range(1, 11) :            
    print(user, "*", el, "=", user * el) 
print()



# Observation: 
# for el in range(1, 11) :            
# el is a element variable here, 
# if you print el = 1 to 10 

# but 
# when we do this, seq = range(1, 11) : 
# Now seq is not variable we can actually print every element with range using seq, just like list 
# Already done at the start of range basics. 
