# 6. Write a Python program to map two lists into a dictionary.

keys = ["name", "age", "city"]
values = ["Kaushal", 22, "Siliguri"]

my_dict = dict(zip(keys, values))

print("Keys list:", keys)
print("Values list:", values)
print("Mapped dictionary:", my_dict)
