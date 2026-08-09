def fun(sum,i,n):
    if i>n:
        print(sum)
        return
    fun(sum+i,i+1,n)
print(fun(0,1,4))