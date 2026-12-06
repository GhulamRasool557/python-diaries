# [] -> list 
# () -> tuple 
# {} -> dictionary 

print("Dictionary Methods")
print()


# method 01: keys()
print("Method 01: keys()")      # returns all the keys 
student = {
    "name" : "Rizwan", 
    "subject" : {
        "bio" : 68,
        "che" : 53,
        "phy" : 78,
        "math" : 85
    }
}

print("All keys in list:", student.keys())

print("Total number of keys:", len(student))
# type casting in list 
print("type cast in list:", list(student.keys()))
print()


# method 02: values() 
print("Method 02: values()")        # returns all the values 
print("All values in list:", list(student.values()))
print()


# method 03: items() 
print("Method 03: items()")  # returns all (key, value) pairs as tuples
print(student.items())

# type cast in list 
list_pairs = list(student.items())
print("accessing index 0 pair using list:", list_pairs[0])
print("accessing index 1 pair using list:", list_pairs[1])
# print(list_pairs[2])    # IndexError: list index out of range
print()

# method 04: get()
print('method 04: get("key")')     # returns the key according to value

# How this method is different from simple way of getting value like
print("Before")
# print(student["name2"])      # returns "KeyError" if key donot exists 
print("After")
print(student.get("name2"))   # returns None 
print()

# method 05: update(newDict)
print("Method 05: update(newDict)")     # insert the specified items to the distionary 
student.update({"city" : "Lahore" })
print(student)

# OR 
new_dic = {"Country" : "Pakistan", "Age" : 23}
student.update(new_dic)
print(student)

# other way 
# student["city"] = "Kandhkot"     # Both are same yet. 

# Observation: if you first add new pair using update method in the dictionary and then check suggestion list using the assignment operator, you will not see the new pair inserted by update method 
# but you will see suggestion if new pair is already present or inserted using assignment operator !
# WHY ?  
