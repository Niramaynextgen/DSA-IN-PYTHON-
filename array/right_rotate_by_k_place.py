# it's a brute force approach which give an tle error in leetcode
"""
def k_rotation(nums,k):
    n,j = len(nums),0
    while k>j:
        temp = nums[n-1]
        for i in range(n-2,-1,-1):
            nums[i+1] = nums[i]
        nums[0] = temp
        j += 1
    return nums

x = [5,-2,3,9,0,6,10,7]
print(k_rotation(x,5))
"""

def k_rotation(nums,k):
    n= len(nums) 
    r = k%n
    for _ in range(0,r):
        e = nums.pop()
        nums.insert(0,e)
    return nums


x = [5,-2,3,9,0,6,10,7]
print(k_rotation(x,5))