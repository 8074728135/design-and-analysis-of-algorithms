nums = [1,2,3,1]

def rob(arr):
    prev = curr = 0
    for x in arr:
        prev, curr = curr, max(curr, prev + x)
    return curr

print(max(rob(nums[:-1]), rob(nums[1:])))