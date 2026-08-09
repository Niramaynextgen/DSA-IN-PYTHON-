def bubble(nums):
    n = len(nums)
    for i in range(n-2,0,-1):
        is_swap = False
        for j in range(0,i):
            if nums[j]>nums[j+1]:
                nums[j],nums[j+1]=nums[j+1],nums[j]
                is_swap=True
        if is_swap == False: break