from itertools import combinations

arr = [45, 34, 4, 12, 5, 2]
target = 42

n = len(arr)
left = arr[:n//2]
right = arr[n//2:]

L = []
for i in range(len(left)+1):
    for comb in combinations(left, i):
        L.append(sum(comb))

R = []
for i in range(len(right)+1):
    for comb in combinations(right, i):
        R.append(sum(comb))

best = float('inf')
res = 0

for x in L:
    for y in R:
        if abs(target - (x+y)) < best:
            best = abs(target - (x+y))
            res = x+y

print(res)