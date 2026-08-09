class solution(object):
    def best(self,prices):
        max_profit,n = 0,len(prices)
        for i in range(1,n):
            if prices[i-1] < prices[i]: max_profit += prices[i] - prices[i-1]
        return max_profit

algo = solution()
x = [7,1,5,3,6,4]
print(algo.best(x)) 