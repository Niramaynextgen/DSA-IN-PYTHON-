count = 0
def func(x,n):
    global count #here global is mandatory other then it show error like unbonded or if you take count in side func() it will show error of 996.
    if count == n:
        return 
    print(x) 
    count += 1 # head recursion
    func(x,n)

print(func(15,4))


def fun(x,y):
    if y == 0:
        return
    fun(x,y-1) # tail recursion 
    print(x)

print(fun(15,4))

# both above question can do same think by head and tail if we just change print and func or fun place.

def number(x,n):
    if x == n:
        return
    print(x)
    number(x+1,n)
print(number(1,16))

def number1(x,n):
    if x == n:
        return
    number1(x+1,n)
    print(x)
print(number(1,16))