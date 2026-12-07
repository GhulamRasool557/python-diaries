# range
# Range functions returns a sequence of numbers, starting from 0 by default, and increments by 1 (by default), and stops before a specified number. 

# range(start?, stop, step?)    # step (size -> increase)

# el is element 
# by default start from 0
# minimun value of stop condition possible 
# stop condition is not included 
# step tell the increase in size (update) by default is 1 

print(range(5))
print()

# range of 5 
print("Simpe way")
seq = range(5)          # what is seq their, list ? 
print(seq[0])
print(seq[1])
print(seq[2])
print(seq[3])
print(seq[4])
# print(seq[5])   # IndexError: range object index out of range
print()

# same thing using for loop
print("using for loop") 
seq = range(10)     # indexes and value -> same, starting from 0 to 9 
for i in seq : 
    print(i)
print()


# Using only stop 
print("range of 5")
for el in range(5) :    # directly (have not used seq)
    print(el)
print()

# Using start and stop 
print("range: start 1, stop 5")
for el in range(1, 5) : 
    print(el)
print()

# using start, stop and step 
print("range: start 1, stop 5, step 2")
for el in range(1, 5, 2) : 
    print(el)
