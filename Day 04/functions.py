str = "i am a coder"
print("String is:", str)

print("Functions")

# endswith
print("endswith:", str.endswith("er"))       # True 

# capitalize - original string remain unchange 
print("capitalize:", str.capitalize())     
# print(str)

# replace - can be word 
print("replace:", str.replace("coder", "programer"))

# find - returns 1 if not found 
print("find:", str.find("am"))       # return 1st index of 1st occurrence 

# count 
print("count:", str.count("a"))       # counts the occurrence of substr in str
