# attempt_2: 

# Qs: From a file "practice_02.txt" containing numbers separated by comma, print the count of even numbers.

count = 0
# odd = 0
with open("practice_02.txt", "r") as f : 
    data = f.read()
    print(data)

    nums = data.split(",")      # into the list and splits by comma. 
    # print(nums)

    for val in nums :
        if (int(val) % 2 == 0) : 
            count += 1
        else : 
            # odd += 1
            pass

print("Even number/s count:", count)
# print("Odd number/s count:", odd)
