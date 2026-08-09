class solution(object):
    def triplet(self,nums):
        n = len(nums)
        for i in range(1,n):
            if nums[i-1] < nums[i] < nums[i+1]:
                return True
            else: return False

algo = solution()
x = [1,2,3,4,5]
y = [5,4,3,2,1]
z = [2,1,5,0,4,6]
print(algo.triplet(x))
print(algo.triplet(y))
print(algo.triplet(z))

#wrong approach 
