# Python can be used to perform operations on a file. (read & write data)

# Types of all files 
# 1. Text Files: .txt, .docx, .log, etc...
# 2. Binary Files: .mp4, .mov, .png, .jpeg, etc...


# Open, read and close File 
# ---------------------------
# f = open("file_name", "mode")  # default mode = r (read)


f = open("demo.txt", "r")
# data = f.read()       # reads entire file 
# print(data)   
# print(type(data))   # string 

line1 = f.readline()     # reads one line at a line 
print(line1)

line2 = f.readline()     # reads one line at a line 
print(line2)

line3 = f.readline()     # reads one line at a line 
print(line3)

f.close()


# check the code for everyline ! 