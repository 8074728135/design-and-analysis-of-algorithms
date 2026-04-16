points = [(1,1),(4,6),(8,1),(0,0),(3,3)]

points.sort()
hull = []

for p in points:
    while len(hull) >= 2:
        x1,y1 = hull[-2]
        x2,y2 = hull[-1]
        x3,y3 = p
        if (x2-x1)*(y3-y1)-(y2-y1)*(x3-x1) <= 0:
            hull.pop()
        else:
            break
    hull.append(p)

print(hull)