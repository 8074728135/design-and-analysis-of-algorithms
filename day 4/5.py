import itertools

cost = [[3,10,7],[8,5,12],[4,6,9]]

n = len(cost)
min_cost = float('inf')
best = None

for perm in itertools.permutations(range(n)):
    total = 0
    for i in range(n):
        total += cost[i][perm[i]]
    if total < min_cost:
        min_cost = total
        best = perm

print(best, min_cost)