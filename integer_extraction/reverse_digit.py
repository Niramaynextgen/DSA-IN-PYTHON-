def reverse_digit(nums):
    count = 0
    while nums>0:
        n = nums%10
        nums = nums//10
        count = count*10 + n
    return count

x = reverse_digit(5873)
print(x)