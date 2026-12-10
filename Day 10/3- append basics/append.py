# append 

# "a": Open for writing. The file is created if it does not exist. The stream is positioned at the end of the file. Subsequent writes to the file will always end up at the then current end of file, irrespective of any intervening fseek(3) or similar. 

# "a+": Open for reading and writing. The file is created if it does not exist. The stream is positioned at the end of the file. Subsequient writes to the file will always end up at the then current end of file, irrespective of any intervening fseek(3) and similar. 

f = open("demo.txt", "a+")

# f.write("abc")        # at the end 
print(f.read())
f.write("ABC")

f.close()
