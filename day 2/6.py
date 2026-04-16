board = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]

m, n = len(board), len(board[0])

for i in range(m):
    for j in range(n):
        live = 0
        for x in range(max(0,i-1), min(m,i+2)):
            for y in range(max(0,j-1), min(n,j+2)):
                live += board[x][y]
        live -= board[i][j]

        if board[i][j] == 1 and (live < 2 or live > 3):
            board[i][j] = -1
        if board[i][j] == 0 and live == 3:
            board[i][j] = 2

for i in range(m):
    for j in range(n):
        if board[i][j] > 0:
            board[i][j] = 1
        else:
            board[i][j] = 0

print(board)