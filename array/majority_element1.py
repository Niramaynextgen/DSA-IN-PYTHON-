from collections import defaultdict
class solution(object):
    def majority(self,nums):
        count = defaultdict(int)
        for n in nums:
            count[n] += 1
            if len(count) <= 2:
                continue
            new_count = defaultdict(int)
            for n, i in count.items():
                if i >1:
                    new_count[n] = i-1
            count = new_count
        r = []
        for n in count:
            if nums.count(n) > len(nums)//3:
                r.append(n)
        return r

algo = solution()
x = [2,2]
print(algo.majority(x))