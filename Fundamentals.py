MOD = 10**9 + 7

values = [12,34,56,78,90]
new = []
result = 10
for val in values:
    app = (result + val) % MOD 
    new.append(app)    

print(new)
print(-7%3)

#find a number which appears once not twice

def notwice(nums):
    target = 0
    for num in nums:
        target ^= num
    return target
x = [4,1,2,1,2]
a = notwice(x)
print(a)

#valid palidrone 

class palidrome :
    def valid(self,n):
        m = n[::-1]
        d = list(m)
        c = "".join(d)
        if n == m:
            print(f"{n} is palidrone")
        else:
            print(f"{n} is not a palidrone")

gfg = palidrome()

gfg.valid("ababab")
gfg.valid("HelloolleH")
