def count_digit(nums):
    count  = 0 
    while nums>0:
        nums = nums//10
        count += 1
    return count

x = count_digit(5873)
print(x)

# time complexity O(log(base10)(N)) and space complexity O(1)