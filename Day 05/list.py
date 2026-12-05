# indentation is proper spacing in the python. 
# like in C++ "{}" is used but in python indentation. 

# List 

marks = [94.4, 87.5, 95.2, 66.4, 45.1]

print(marks)
print(type(marks))
print(len(marks))

print(marks[0])
print(marks[1])

student = ["Ghulam Rasool", 23, "Malik", "Tangwani"]
print(student)
student[0] = "Gh Rasool"        # allowed in list but not in string
student[1] = 20

print(student)
print(len(student))

# print(student[5])         # IndexError: list index out of range
