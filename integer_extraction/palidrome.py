def palidrome(nums):
    count,a= 0, nums
    while nums>0:
        n = nums%10
        nums = nums//10
        count = count*10 + n
    if count == a :
        return "true, palidrome"
    else:
        return "false, not palidrome"
x = palidrome(121)
y = palidrome(234)
print(x)
print(y)