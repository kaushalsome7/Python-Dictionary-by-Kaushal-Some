# 8. Write a Python program to create a dictionary from a string.
# Note: Track the count of the letters from the string.
# Sample string: 'MCA1stsem'

text = input("Enter a string (e.g., MCA1stsem): ")
char_count = {}

for ch in text:
    if ch in char_count:
        char_count[ch] = char_count[ch] + 1
    else:
        char_count[ch] = 1

print("Character count dictionary:", char_count)
