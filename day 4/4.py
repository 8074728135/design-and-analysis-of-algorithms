import itertools, math

cities = [(1,2),(4,5),(7,1),(3,6)]

start = cities[0]
others = cities[1:]

min_dist = float('inf')
best_path = []

for perm in itertools.permutations(others):
    path = [start] + list(perm) + [start]
    dist = 0
    for i in range(len(path)-1):
        dist += math.dist(path[i], path[i+1])
    if dist < min_dist:
        min_dist = dist
        best_path = path

print(min_dist)
print(best_path)