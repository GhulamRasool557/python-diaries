# pass Statement 
# pass is a null statement that does nothing. It is used as a placeholder for future code.

# if we do not write pass with the body, it will give error 
# IndentationError: expected an indented block after 'for' statement on line 8

# You can uncomment and see the error 
# for el in range(10) :    
    # empty 


# pass usage
for el in range(10) : 
    pass                # we will write some code in future 

if el > 5 :             
    pass 

print("Can u read me ?")


# Observation: 
# if i > 5 :        # this will give error due to i   
    # pass 

# IndentationError: expected an indented block after 'if' statement on line 23
# because i is not defined ! 
