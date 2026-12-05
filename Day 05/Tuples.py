# Tuple 
# tuples are immutable unlike list 

empty_tuple = ()     
print(type(empty_tuple))
print(empty_tuple)


incorrect_tuple1 = (1)
print(type(incorrect_tuple1))      # this is not tuple ! 
print(incorrect_tuple1)    

incorrect_tuple1 = ("Hello world")
print(type(incorrect_tuple1))      # this is not tuple ! 
print(incorrect_tuple1)   

correct_tuple = (1,)    
print(type(correct_tuple))      # This is Correct tuple 
print(correct_tuple)


tuple = (3, 1, 4, 2)
print(type(tuple))

print(tuple[0])
print(tuple[1])

print(tuple[1:3])
