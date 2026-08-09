class solution :
    def remove(self,nums,val) :
        result = []
        for i in range(len(nums)):
            if nums[i-1] != val : result.append(nums[i-1])
        nums[:] = result
        a = len(nums)
        return a
    
algo = solution()
x = [3,2,2,3]
y = 2

print(algo.remove(x,y))
