# Qs 02: WAP to check if a list contains a palindrome of elements.
print("Qs 02: WAP to check if a list contains a palindrome of elements.")

list1 = [1, 2, 3, 2, 1]
copy_list1 = list1.copy()
copy_list1.reverse()

if (list1 == copy_list1):
    print("Palandrom")
else:
    print("Not Palandrom")


list2 = ["m", "a", "a", "m"]
copy_list2 = list2.copy()
copy_list2.reverse()

if (list2 == copy_list2):
    print("Palandrom")
else:
    print("Not Palandrom")
    