# How to use slicing ? 
# str[starting_index : ending_index]    # ending index is not included 

str = "Epic Coding"

# length of the string is 11 
# indexing 0 to 10 

print(str[1 : 4])      # pic
print(str[:4])     # Epic 
print(str[1:])     # pic Coding

print(str[:11])    # Epic Coding - is same as print(str[:len(str)])


# Negative Indexing - ending index is not included 
print("Negative indexing in slicing")

str1 = "Apple"

print(str1[-3:-1])      # pl
print(str1[-5:-2])      # App