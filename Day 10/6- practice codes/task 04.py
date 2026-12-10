# WAF to find in which line of the file does the word "learning" occur first. Print -1 if word not found. 

def check_for_line() :
    word = "learning"
    data = True     # as we don't know the end of file.
    line_no = 1
    with open("practice.txt", "r") as f :
        while data : 
            data = f.readline()
            if (word in data) :     # check if found 
                print(line_no)
                return 
            line_no += 1

    print("Not Found")        
    return

check_for_line()
