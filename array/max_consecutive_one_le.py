class solution :
    def max_value(self,nums):
        i,n,count,max_count = 0,len(nums),0,0
        while i<n:
            if nums[i] == 1:
                count +=1
                if max_count < count :
                    max_count = count
                i +=1
            else:
                count = 0
                i += 1
        return max_count
    
dele = solution()
x = [1,1,0,1,0,1,1,1,1,0,1,1]
a = dele.max_value(x)
print(a)