def fabonacci(N):
    if N==1 or N==0: return N
    return fabonacci(N-1) + fabonacci(N-2)
print(fabonacci(7))