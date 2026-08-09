"""1.class Solution(object):
    def removeDuplicates(self,nums):
        hashset= set()
        for i in range(len(nums)):
            if nums[i-1] != nums[i]: hashset.add(i)
        a = len(hashset)
        return a"""

"""2.class Solution(object):
    def removeDuplicates(self, nums):
        result = sorted(set(nums))
        return result"""

"""3.class Solution(object):
    def removeDuplicates(self, nums):
        if not nums:
            return 0
        insertpos = 1
        for i in range(1,len(nums)):
            if nums[i] != nums[insertpos-1] : 
                nums[insertpos] = nums[i]
                insertpos +=1
        return insertpos"""

"""algo = Solution()
n = [1,1,2]
m = [0,0,1,1,1,2,2,3,3,4]
print(algo.removeDuplicates(n))
print(algo.removeDuplicates(m))"""