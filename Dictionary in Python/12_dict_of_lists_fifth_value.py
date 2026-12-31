# 12. Write a Python program to create a dictionary of keys x, y, and z where each key has
# as value a list from 11-20, 21-30, and 31-40 respectively.
# Access the fifth value of each key from the dictionary.

my_dict = {
    'x': list(range(11, 20)),
    'y': list(range(21, 30)),
    'z': list(range(31, 40))
}

print(my_dict)

# Access the fifth value (index 4)
print(my_dict['x'][4])
print(my_dict['y'][4])
print(my_dict['z'][4])

# Print each key with its list
for key, value in my_dict.items():
    print(key, "has value", value)
