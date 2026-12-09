# When a function calls itself repeatedly 

# prints n to 1 backwards
print("backward numbers from 5 to 1: ", end="")
def show(n) :
    if (n == 0) :       # Base condition 
        return 
    print(n, end=" ")            # Task working 
    show(n - 1)         # Update 
    # print("End")

show(5)
print()


# Factorial 
def fact(n) : 
    if (n == 0 or n == 1) : 
        return 1 
    else : 
        return n * fact(n - 1)

print("Factorial of number 6:", fact(6))
