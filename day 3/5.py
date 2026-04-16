arr = [2,3,4,7,11]
k = 5

missing = 0
num = 1
i = 0

while True:
    if i < len(arr) and arr[i] == num:
        i += 1
    else:
        missing += 1
        if missing == k:
            print(num)
            break
    num += 1