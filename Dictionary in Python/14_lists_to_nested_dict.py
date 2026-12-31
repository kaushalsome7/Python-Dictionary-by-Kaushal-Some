# 14. Write a Python program to convert more than one list to a nested dictionary.
# Original lists:
# ['S001', 'S002', 'S003', 'S004']
# ['Adina Park', 'Leyton Marsh', 'Duncan Boyle', 'Saim Richards']
# [85, 98, 89, 92]
# Nested dictionary:
# [{'S001': {'Adina Park': 85}}, {'S002': {'Leyton Marsh': 98}},
#  {'S003': {'Duncan Boyle': 89}}, {'S004': {'Saim Richards': 92}}]

student_id = ['S001', 'S002', 'S003', 'S004']
student_name = ['Adina Park', 'Leyton Marsh', 'Duncan Boyle', 'Saim Richards']
student_grade = [85, 98, 89, 92]

result = []

for i in range(len(student_id)):
    inner_dict = {student_name[i]: student_grade[i]}
    outer_dict = {student_id[i]: inner_dict}
    result.append(outer_dict)

print("Nested dictionary:")
print(result)
