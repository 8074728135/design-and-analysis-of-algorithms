arr = [5,10,15,20,25,30,35,40,45]
key = 20

l, r = 0, len(arr)-1
count = 0

while l <= r:
    count += 1
    mid = (l+r)//2
    if arr[mid] == key:
        print(mid+1, count)
        break
    elif arr[mid] < key:
        l = mid+1
    else:
        r = mid-1