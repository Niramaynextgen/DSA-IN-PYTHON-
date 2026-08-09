class solution(object):
    def third(self,nums):
        nums.sort()
        counter = 1
        if len(nums) < 3:  return max(nums)
        for i in range(len(nums)-2,-1,-1):
            if nums[i] != nums[i+1]: counter += 1
            if counter == 3 : return nums[i]
        return -1

algo = solution()
x = [2,2,3,1]
print(algo.third(x))
