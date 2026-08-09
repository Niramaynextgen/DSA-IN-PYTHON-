def s_pali(s,):
    n,left,right = len(s),0,n-1
    while left<right:
        if s[left] !=s[right]: return False
        left+=1
        right-=1
    return True


a = "mom"
b = "nitan"
print(s_pali(b))