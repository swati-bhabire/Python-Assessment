# Tuple assessment
#1. Write a Python program to create a tuple
t1 = (1, 2, 3, 4, 5)
print(t1)

#2. Write a Python program to create a tuple with different data types
t2 = ("Python", 0.244, 1, True, [1, 2, 3])
print(t2)

#3. Write a Python program to unpack a tuple in several variables.
t3 = 1, 2, 3
print(t3)
a1, a2, a3 = t3
print(a1 + a2 + a3)

#4. Write a Python program to add an item in a tuple.
t4 = (10, 20, 30)
new_num = (40,)
new_tuple = t4 + new_num
print("Updated tuple: ", new_tuple)

#5. Write a Python program to convert a tuple to a string.
t5 = ('s', 'w', 'a', 't', 'i')
result = ''.join(t5)
print(result)

#6. Write a Python program to reverse a tuple.
t6 = (1, 2, 3, 4, 5)
rev_tuple = t6[::-1]
print(f'Reversed Tuple: {rev_tuple}')

#7. Write a Python program to convert a list to a tuple.
l1 = [1, 2, 3, 4, 5]
print(l1)
list_to_tuple = tuple(l1)
print('List to tuple: ', list_to_tuple)

#8. Write a Python program to remove an item from a tuple.
t8 = (12, 34, 99, 23, 8, 43, "a")
list_t8 = list(t8)
list_t8.remove("a")
print("removed tuple: ", list_t8)

#9. Write a Python program to slice a tuple.
t9 = (10, 20, 30, 40, 50)
t9_slice = t9[:3]
t9_slice = t9[3:]
t9_slice = t9[1:3]
print("Sliced tuple: ", t9_slice)