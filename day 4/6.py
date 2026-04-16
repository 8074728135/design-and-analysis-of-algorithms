import itertools

weights = [2,3,1]
values = [4,5,3]
capacity = 4

n = len(weights)
max_value = 0
best = []

for r in range(n+1):
    for comb in itertools.combinations(range(n), r):
        w = sum(weights[i] for i in comb)
        v = sum(values[i] for i in comb)
        if w <= capacity and v > max_value:
            max_value = v
            best = comb

print(best, max_value)