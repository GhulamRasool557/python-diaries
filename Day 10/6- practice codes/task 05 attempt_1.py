# attempt_1: 

# Qs: From a file "practice_02.txt" containing numbers separated by comma, print the count of even numbers. 

# steps: 
# 1-) individual number 
# 2-) parse / casting to integer


count = 0 
# odd = 0
with open("practice_02.txt", "r") as f :
    data = f.read()
    print(data)

    num = ""
    for i in range(len(data)) : 
        if (data[i] == ",") : 
            # print(int(num))

            if (int(num) % 2 == 0) : 
                # print("even")
                count += 1
            else : 
                # print("odd")
                # odd += 1
                pass 

            num = ""
        else : 
            num += data[i]

    # print(int(num))
    if (int(num) % 2 == 0) : 
        # print("even")
        count += 1
    else : 
        # print("odd")
        # odd += 1
        pass 

print("Even number/s count:", count)
# print("Odd number/s count:", odd)
