class solution(object):
    def number(self,nums):
        result,count,n =0,0,len(nums)
        for i in range(n):
            if nums[i] == 0 : 
                count +=1
            else: 
                count = 0
            result +=count
        return result
    
algo = solution()
x = [1,3,0,0,2,0,0,4]
y = [0,0,0,2,0,0]
print(algo.number(x))
print(algo.number(y))