m, n, N, i, j = 2, 2, 2, 0, 0

dp = [[0]*n for _ in range(m)]
dp[i][j] = 1
count = 0

for _ in range(N):
    temp = [[0]*n for _ in range(m)]
    for x in range(m):
        for y in range(n):
            if dp[x][y] > 0:
                val = dp[x][y]
                if x == 0: count += val
                else: temp[x-1][y] += val
                if x == m-1: count += val
                else: temp[x+1][y] += val
                if y == 0: count += val
                else: temp[x][y-1] += val
                if y == n-1: count += val
                else: temp[x][y+1] += val
    dp = temp

print(count)