# Reading from the file 

# "r": Open text file for reading. The stream is positioned at the beginning of the file.   (default mode)
# FileNotFoundError: [Errno 2] No such file or directory: 'demo2.txt'

# "r+": Open for reading and writing. The stream is positioned at the beginning of the file.    (overwrite from start when writing).
# FileNotFoundError: [Errno 2] No such file or directory: 'demo2.txt'

f = open("demo.txt", "r+")

# f.write("DEF")

data = f.read()
print(data)

f.close()
