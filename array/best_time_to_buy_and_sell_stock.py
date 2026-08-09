"""class solution(object):
    def best(self,nums):
        max_profit, n  = 0, len(nums)
        for i in range(0,n-2):
            for j in range(i+1,n-1):
                profit = nums[j] - nums[i]
                if profit > max_profit : max_profit = profit
        return max_profit  """  
class solution(object):
    def best(self,nums):
        min_price, max_profit, n = nums[0],0, len(nums)
        for i in range(0,n):
            current_value = nums[i]
            if current_value < min_price: min_price = current_value
            else: max_profit = max(max_profit,current_value-min_price)
        return max_profit
algo = solution()
x = [7, 1, 5, 3, 6, 4]
y = [7,6,4,3,1]
print(algo.best(x))
print(algo.best(y))