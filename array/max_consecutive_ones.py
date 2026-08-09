class solution(object):
    def maxones(self,nums):
        max_count,count = 0,0
        n = len(nums)        
        for i in range(0,n):
            if nums[i] == 1 : 
                count += 1
                max_count = max(max_count,count)
            else:
                count = 0
        return max_count

algo = solution()
x = [1,1,0,1,1,1]
y = [1,0,1,1,0,1]
print(algo.maxones(x))
print(algo.maxones(y))