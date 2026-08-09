def fequency(nums):
    fequency_dict  = dict()
    for i in range(0,len(nums)):
        if nums[i] in fequency_dict:  # remaimber one this nums[i] is our index for dict not i 
            fequency_dict[nums[i]] += 1
        else: 
            fequency_dict[nums[i]] = 1
    return fequency_dict

x = [5,6,7,7,1,9,1,11,1,1,1,5,1,1]
v = fequency(x)
print(v)