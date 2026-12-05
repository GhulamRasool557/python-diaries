# List methods 

print("Search for Python Documentation to learn different methods")

list = [3, 4, 1]
print("List:", list)
print()


print("Append method - 2")
list.append(2)      # also called as Mutating the list 
print(list)
print()

print("Sorting method")       
print(list.sort())  # it self return nothing (None)
print(list)
print()

print("Sorting in descending order")
print(list.sort(reverse=True))
print(list)
print()

print("Inserting in the list - index 1 with value 20")
list.insert(1, 20)       # Add new value at the index - (Do not replace)
print(list)
print()

print("Remove in the list - remove value 20") 
# list.remove(5)          # ValueError: list.remove(x): x not in list
list.remove(20)         # remove first occurence of element by value
print(list)
print()

print("Pop in the list - remove index 2")
# list.pop(5)            # IndexError: pop index out of range
list.pop(2)          # remove the value by index 
print(list)
print()


new_list = ["banana", "Mango", "Apple", "mango", "Banana", "apple"]
print("new list:", new_list)
print()


print("Sorting")
new_list.sort()     
print(new_list)     # Observation: Capital letter comes first in sorting 
print()

print("Sorting in descending order")
new_list.sort(reverse=True)
print(new_list)
print()
