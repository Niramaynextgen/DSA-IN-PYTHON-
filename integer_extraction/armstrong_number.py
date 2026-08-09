def armstrong(nums):
    count,a, b= len(str(nums)), nums, 0
    while a>0:
        n = a%10
        a = a//10
        b = b + n**count
    if b == nums:
        return "true"
    else:
        return "false"
    
x = armstrong(153)
print(x)