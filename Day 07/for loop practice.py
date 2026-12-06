# Q1: 
print("Qs 01: Print the element of the following list using for loop")

list = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

for val in list : 
    print(val)

print()


# Q2: 
print("Qs 02: Search for a number x in this tuple using for loop")
print("[1, 4, 9, 16, 25, 36, 49, 64, 81, 100]")

list = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]       
search = int(input("Search a number: "))

for val in list :           # Linear Search (Search each index)
    if (val == search) : 
        print("Number found at index", list.index(search))
        break
else :                      # Good thing to see, here we don't need to make bool. Happy ! 
    print("Number not found")

print()
