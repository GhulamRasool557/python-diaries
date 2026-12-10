# Trying to open the file with new way !
# with automatically closes the file. 


# reading from the file 
with open("demo.txt", "r") as f :   # as stand for alias
    data = f.read()
    print(data)

# writing in the file
with open("demo.txt", "w") as f :
    f.write("New data")