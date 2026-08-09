class solution:
    def posneg(self,nums):
        # not an ideal case for any test case
        """n, variable = len(nums),0
        for i in range(0,n):
            if variable > nums[i]:
                variable = nums[i]
        find = -(variable)
        for i in range(0,n):
            if find in nums : 
                return find
            else:
                return -1"""
# this one is an approach but still need to be reach optimal becase it give me O(n*n)
#brute force approach 
class Solution(object):
    def findMaxK(self, nums):
        n, max_val = len(nums),-1
        for i in range(0,n):
            val = nums[i]
            for j in range(0,n):
                if nums[j] == -val and i !=j:
                    max_pair_val = abs(val)
                    if max_pair_val > max_val:
                        max_val = max_pair_val
        return max_val
        

x = [-1,10,6,7,-7,1]
y = [-10,8,6,7,-2,-3]
z = [-1,2,-3,3]
leet = Solution()
print(leet.findMaxK(x))
print(leet.findMaxK(y))
print(leet.findMaxK(z))