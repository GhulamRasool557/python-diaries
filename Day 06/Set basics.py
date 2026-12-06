# Set in Python 
# Def: Set is the collection of the unordered(random) items. 
# -> Each element in the set must be unique(no repetation) & immutable(unchanged). 

# So, we can store int, float, string, tuple because they are immutable 
# But we can not store list and dictionay because they are mutable. 

# empty set - wrong 
wrong_EmptySet = {}
print(type(wrong_EmptySet))     # type is Dictionary Not set 
print()

# empty set - correct 
empty_set = set()      # correct empty set 
print(type(empty_set))
print()

# set 
collection_set = { 1, 2, 2, 2, "hello", "world", "world", 4}
print(collection_set)
print(type(collection_set))
print(len(collection_set))   # total number of items 
print()


# methods - add(), remove(), pop(), clear() 
collection = set()
collection.add(1)
collection.add(2)
collection.add("Epic coding")
collection.add(3)
collection.add(1)
collection.add((1, 2, 3))       # tuple 
# collection.add([1, 2, 3])   # TypeError: cannot use 'list' as a set element (unhashable type: 'list'). No list allowed
print(collection)
print("Length of collection(list):", len(collection))

# method - remove() 
collection.remove(2)
print(collection)

# method - pop()
print("Pop random value in set:", collection.pop())

# method - clear()
collection.clear()
print(collection)

