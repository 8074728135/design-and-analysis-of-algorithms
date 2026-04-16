from itertools import combinations

arr = [3,34,4,12,5,2]
target = 15

n = len(arr)
left = arr[:n//2]
right = arr[n//2:]

L = set()
for i in range(len(left)+1):
    for comb in combinations(left, i):
        L.add(sum(comb))

found = False

for i in range(len(right)+1):
    for comb in combinations(right, i):
        if target - sum(comb) in L:
            found = True

print(found)