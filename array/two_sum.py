 
#brute force solution time complexity O(n^2) we need to correct it in optimalized solution. space complexity O(1) 
"""class solution:
    def twosum(self, nums, target):
        n = len(nums)
        for i in range(n):
            for j in range(i+1,n):
                if nums[i] + nums[j] == target:
                    return [i,j]
        return -1
"""

class solution:
    def twosum(self,nums,target):
        n, hash_map = len(nums), {}
        for i in range(0,n):
            remaining  = target - nums[i]
            if remaining in hash_map:
                return [hash_map[remaining],i]
            hash_map[nums[i]] = i
x = [5,9,1,2,4,15,6,3]
y = 13
ac = solution()
c = ac.twosum(x,y)
print(c)