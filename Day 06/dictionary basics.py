# Dictionary 
# Word (key) : Meaning (value)
# No duplicate key is allowed in the dictionary ! 


# 1st Dictionary
null_dict = { }
print("Null Dictionary:", null_dict)
print()

# 2nd Dictionary 
info = {
    "key": "value",
    "Topic" : ("dictionary", "set"),        # tuple 
    "name": "John Wick",
    "subjects" : ["python", "C++"],   # list 
    "learning" : "Python",
    "age" : 23, 
    "is_adult" : True, 
    "marks" : 94.4
}

# print(info)
print("Topics:", info["Topic"])
print("Name:", info["name"])
print("Subjects:", info["subjects"])
print("Learning:", info["learning"])
print()

info["name"] = "Ghulam Rasool"       # if exist then overwrite  
info["surname"] = "malik"           # if not then make new (key,value) pair 

print(info)
print()


# 3rd Dictionary - nested dictionary 
student = {
    "name" : "Rizwan", 
    "subject" : {
        "bio" : 68,
        "che" : 53,
        "phy" : 78,
        "math" : 85
    }
}

print(student)
print("All subjects:", student["subject"])
print("marks in chemistry:", student["subject"]["che"])
print()
