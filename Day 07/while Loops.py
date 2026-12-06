# Loops - while and for  
# Loops are used to repeat instructions 

# print hello 5 times 
print("Simple way")
print("Hello")  # 1
print("Hello")  # 2
print("Hello")  # 3 
print("Hello")  # 4
print("Hello")  # 5

print()
# Here if we want print 100 or 10k times then ? 
# Repetition and Redundance is not good practice in coding.

# while loop - Body will execute until the condition is True 

print("While Loop")

count = 1      # Iterator (i, j, x, y) 
while count <= 5:       # Condition will decide the Iteration 
    print("Hello")
    count += 1

print("Count value:", count)
print()

i = 0 
while i < 5 :
    print("Epic Coding", i)
    i += 1 
    # i++       # wrong ! 

print("i value:", i)         
print()

# Qs: print the number from 10 to 20
print("Qs: print the number from 10 to 20")

x = 10 
while x <= 20 : 
    print(x)  
    x += 1

print("x value:", x)
print()

# print numbers from 10 to 5
print("print numbers from 10 to 5")

y = 10 
while y >= 5 : 
    print(y)
    y -= 1 

print("y value:", y)
print()