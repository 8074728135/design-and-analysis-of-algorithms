nums = [3, 7, 3, 5, 2, 5, 9, 2]

unique = []

for x in nums:
    if x not in unique:
        unique.append(x)

print(unique)