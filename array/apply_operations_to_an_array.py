class solution:
    def apply(self,nums):
        result = []
        for i in range(len(nums)-1):
            if nums[i] == nums[i+1] : nums[i],nums[i+1] = nums[i]*2,0
            elif nums[i] != nums[i+1]: pass 
         
        for j in range(len(nums)):
            if nums[j] != 0 : result.append(nums[j])
        miss = len(nums)-len(result)
        nums[:] = result + [0]*miss
        return nums
    
    
leet = solution()
x = [1,2,2,1,1,0]
y = [0,1]
print(leet.apply(x))
print(leet.apply(y))