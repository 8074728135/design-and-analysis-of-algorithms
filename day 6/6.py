def median_of_medians(arr, k):
    if len(arr) <= 5:
        return sorted(arr)[k]

    groups = [arr[i:i+5] for i in range(0, len(arr), 5)]
    medians = [sorted(g)[len(g)//2] for g in groups]

    pivot = median_of_medians(medians, len(medians)//2)

    low = [x for x in arr if x < pivot]
    high = [x for x in arr if x > pivot]
    equal = [x for x in arr if x == pivot]

    if k < len(low):
        return median_of_medians(low, k)
    elif k < len(low) + len(equal):
        return pivot
    else:
        return median_of_medians(high, k - len(low) - len(equal))


arr = [12, 3, 5, 7, 19]
print(median_of_medians(arr, 2-1))

arr = [12, 3, 5, 7, 4, 19, 26]
print(median_of_medians(arr, 3-1))

arr = [1,2,3,4,5,6,7,8,9,10]
print(median_of_medians(arr, 6-1))