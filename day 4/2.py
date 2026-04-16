points = [(10,0),(11,5),(5,3),(9,3.5),(15,3),(12.5,7),(6,6.5),(7.5,4.5)]

hull = []

for i in range(len(points)):
    for j in range(len(points)):
        if i != j:
            left = right = 0
            for k in range(len(points)):
                if k != i and k != j:
                    val = (points[j][0]-points[i][0])*(points[k][1]-points[i][1]) - (points[j][1]-points[i][1])*(points[k][0]-points[i][0])
                    if val > 0:
                        left += 1
                    elif val < 0:
                        right += 1
            if left == 0 or right == 0:
                if points[i] not in hull:
                    hull.append(points[i])
                if points[j] not in hull:
                    hull.append(points[j])

print(hull)