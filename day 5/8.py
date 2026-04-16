arr = [3,9,14,19,25,31,42,47,53]
key = 31

l, r = 0, len(arr)-1

while l <= r:
    mid = (l+r)//2
    if arr[mid] == key:
        print(mid+1)
        break
    elif arr[mid] < key:
        l = mid+1
    else:
        r = mid-1