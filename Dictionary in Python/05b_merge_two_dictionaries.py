# 5 (alt). Write a Python script to merge two Python dictionaries.

dict1 = {"a": 100, "b": 200}
dict2 = {"c": 300, "d": 400}

# Make a copy of dict1 so original dict1 is unchanged
merged_dict = dict1.copy()
merged_dict.update(dict2)

print("First dictionary:", dict1)
print("Second dictionary:", dict2)
print("Merged dictionary:", merged_dict)
