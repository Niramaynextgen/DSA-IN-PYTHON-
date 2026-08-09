class solution(object):
    def majority(self,nums):
        hashmap,n = {}, len(nums)//2
        for num in nums:
            hashmap[num]  = hashmap.get(num,0) + 1
            if hashmap[num] > n :
                return num
        return -1

    
algo = solution()
x = [3,2,3]
y = [2,2,1,1,1,2,2]
print(algo.majority(x))
print(algo.majority(y))