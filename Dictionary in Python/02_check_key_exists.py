# 2. Write a Python script to check whether a given key already exists in a dictionary.

my_dict = {"name": "Kaushal", "course": "MCA", "roll": 101}
print("Dictionary:", my_dict)

key = input("Enter the key to check: ")

if key in my_dict:
    print("Yes, the key exists in the dictionary.")
else:
    print("No, the key does not exist in the dictionary.")
