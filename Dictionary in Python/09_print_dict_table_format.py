# 9. Write a Python program to print a dictionary in table format.

data = {
    "Name": ["Amit", "Riya", "Suman"],
    "Age": [21, 22, 23],
    "Course": ["MCA", "MCA", "BCA"]
}

print("Name	Age	Course")
print("-" * 24)
for i in range(len(data["Name"])):
    print(data["Name"][i], "	", data["Age"][i], "	", data["Course"][i])
