def largest(nums):
    max_value,n = nums[0],len(nums)
    for i in range(0,n):
        max_value = max(max_value,nums[i])
    return max_value
x = [55,32,97,-55,45,32,88,24]
print(largest(x))