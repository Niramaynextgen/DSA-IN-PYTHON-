class solution(object):
    def rotate(self,nums,k):
        n = len(nums)
        result = [0]*n
        for i in range(0,n):
            shift = (i+k)%(len(nums))
            result[shift] = nums[i]
        nums[:] = result
        return nums
    
algo = solution()
x = [1,2,3,4,5,6,7]
k = 3
print(algo.rotate(x,k))