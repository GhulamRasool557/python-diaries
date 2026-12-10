# Qs: WAP that replace all occurences of "Java" with "Python" in above file.

with open("practice.txt", "r") as f : 
    read = f.read()

new_data = read.replace("Java", "Python")
print(new_data)

with open("practice.txt", "w") as f :
    f.write(new_data)
