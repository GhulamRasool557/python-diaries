# Writing in the file

# "w": Truncate file to zero length or create text file for writing. The stream is positioned at the beginning of the file.     (overwrite) only new data. 

# "w+": Open for reading and writing. The file is created if it does not exist, otherwise it is truncated. The stream is positioned at the beginning of the file.


# f = open("demo2.txt", "w+")
f = open("demo.txt", "w+")

f.write("I am making the new file.")

# data = f.read()       # truncate the data 
# print(data)

f.close()
