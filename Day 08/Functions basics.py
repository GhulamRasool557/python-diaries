# Function
# Block of statements that perform a specific task

print("Sum function")
def calc_sum(a, b) :     # Function definition - parameters: a and b
    sum = a + b 
    return sum 

print("Sum of 2 and 3:", calc_sum(2, 3))    # Function call - arguments: 2 and 3 

sum = calc_sum(5, 10)   # Function call - arguments: 5 and 10 
print("Sum of 5 and 10:", sum)  


# Average of 3 numbers 
print("Average function")
def calc_avg(a, b, c) : 
    sum = a + b + c 
    avg = sum / 3 
    print(avg)
    return avg 

calc_avg(98, 97, 95)    # 96.66666666666667
