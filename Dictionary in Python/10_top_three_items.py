# 10. Write a Python program to get the top three items in terms of cost in a shop.
# d1 = {'dress': 23, 'pant': 45, 'shoe': 12, 'bungle': 55, 'book': 8}
# Output:
# bungle 55
# pant 45
# dress 23

d1 = {'dress': 23, 'pant': 45, 'shoe': 12, 'bungle': 55, 'book': 8}

# Sort items by value (cost) in descending order
sorted_items = sorted(d1.items(), key=lambda item: item[1], reverse=True)

print("Top three items:")
for item, cost in sorted_items[:3]:
    print(item, cost)
