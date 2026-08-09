def checking(nums):
    n = len(nums)
    for i in range(1,n):
        if nums[i-1]> nums[i]:
            return False
    return True

x = [2,3,4,5,6,7,8]
print(checking(x))