class solution:
    def zeroes(self,nums):
        result = []
        for i in range(len(nums)):
            if nums[i] != 0: result.append(nums[i]) 
        missing_zeroes = len(nums) - len(result)

        return result + [0]*missing_zeroes

algo = solution()
x = [0,1,0,3,12] 
print(algo.zeroes(x))