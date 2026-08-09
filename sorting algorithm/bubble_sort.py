# sorting a list  ny bubble sort 
class bubble:
    def sorting(self,nums: list[int])-> list[int]:
        for i in range(len(nums)):
                swapped = False
                for j in range(1,len(nums)-i):
                    if nums[j-1] > nums[j] : nums[j-1],nums[j] = nums[j],nums[j-1]
        return nums                  
    
m = [1,2,3,4,5]
n = [5,3,7,2,8]
hello = bubble()
print(hello.sorting(m))
print(hello.sorting(n))
 

 
