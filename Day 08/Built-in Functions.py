# Two Types of Functions 

# 1- User defined Functions 

# 2- Built-in Functions 
# print()
# len()
# type()
# range()


# use of sep and endin the print function
# by default sep = " " and end = "\n" in print function 
# sep is , that give space by default and end is new line 
print("Epic Coding", "Ghulam Rasool")   # by default separator sep = " " and end = "\n"
print("Look", "At", "Spaces", sep="")   # sep = ""
print("Look at Malik on same line ", end="")   # end = ""
print("Malik")


# Default Parameters 
# Assigning a default value to parameter, which is used when no argument is passed. 

def cal_prod(a, b=1) :    # give the default value from right to left paramters
    return a * b 

print("Product result:", cal_prod(5))
