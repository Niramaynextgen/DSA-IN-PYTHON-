def second_largest(nums):
    largest,s_largest,n =float("-inf"),float("-inf"),len(nums)
    for i in range(0,n):
        largest = max(largest,nums[i])
    for i in range(0,n):
        if nums[i]>s_largest and nums[i] != largest:
            s_largest = nums[i]
    return s_largest

x = [55,32,97,-55,45,32,88,24]
print(second_largest(x))
