class solution(object):
    def missing(self,nums):
        n = len(nums)+1
        return (n*(n+1)//2 - sum(nums))

         
algo = solution()
b =[3,0,1]
c=[1,2,3,5]
print(algo.missing(c))