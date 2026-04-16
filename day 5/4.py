arr = [12,4,78,23,45,67,89,1]
count = 0

def merge_sort(a):
    global count
    if len(a) > 1:
        mid = len(a)//2
        left = a[:mid]
        right = a[mid:]

        merge_sort(left)
        merge_sort(right)

        i=j=k=0
        while i < len(left) and j < len(right):
            count += 1
            if left[i] < right[j]:
                a[k]=left[i]
                i+=1
            else:
                a[k]=right[j]
                j+=1
            k+=1

        while i < len(left):
            a[k]=left[i]
            i+=1
            k+=1

        while j < len(right):
            a[k]=right[j]
            j+=1
            k+=1

merge_sort(arr)
print(arr)
print(count)