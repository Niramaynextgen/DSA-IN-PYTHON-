def new(nums,left,right):
    if left >= right: 
        print(nums)
        return
    nums[left],nums[right] = nums[right],nums[left]
    return new(nums,left+1,right-1)

x = [5,7,3,2,6,1,5,9]
print(new(x,2,5))