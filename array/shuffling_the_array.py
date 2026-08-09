class solution:
    def shuff(self,nums,val):
        result = []
        for i in range(val):
            result.append(nums[i])
            result.append(nums[val+i])
        return result
    
algo = solution() 
x=[2,5,1,4,3,7]
m = 3
print(algo.shuff(x,m))